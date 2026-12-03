// lib/otp.ts — هستهٔ سیستم کد یک‌بارمصرف (OTP) — پیامک و ایمیل
//
// وظایف این ماژول :
//  • شناسایی خودکار مخاطب: شمارهٔ موبایل ایران (۰۹…، +989…، ارقام فارسی/عربی)
//    یا نشانی ایمیل — و ارسال کد از کانال متناسب (SMS / SMTP) ;
//  • تولید کد ۵ رقمی با مولد رمزنگاری‌امن (crypto.randomInt) ;
//  • ذخیرهٔ «اثر انگشتِ» کد با HMAC-SHA256 — کد خام هرگز ذخیره نمی‌شود ;
//  • اعتبار ۱۰ دقیقه، فاصلهٔ ۹۰ ثانیه‌ای بین دو ارسال، حداکثر ۵ تلاش برای
//    هر کد و سقف ۲ ارسال موفق در هر ۳ دقیقه برای هر شماره ;
//  • ثبت شماره‌های تأییدشده در جدول telephones_verifies (نمایش در پنل
//    مدیریت) و همگام‌سازی اختیاری و غیرمسدودکننده با دفترچه تلفن ملی پیامک.
//
// مهاجرت 2026-11 : otp-codes.json / otp-envois.json / phones.json →
// جداول otp_codes / otp_envois / telephones_verifies. چرخهٔ «بررسی →
// نوشتن» هر کد در تراکنش با SELECT ... FOR UPDATE انجام می‌شود.
//
// مقصدهای (but) کد : "login" (ورود/ثبت‌نام)، "download" (دریافت منابع رایگان) و
// "profil" (تأیید ایمیل/شمارهٔ تماسِ کانالِ مقابل در تکمیل پروفایل خرید).
// کدِ مقصدِ «دانلود» هرگز برای «ورود» پذیرفته نمی‌شود (و برعکس).

import crypto from "node:crypto";
import { query, avecTransaction, type PoolClient } from "./db";
import { envoyerOtpSms, ajouterContactRepertoire, modeSms, groupesConfigures } from "./sms";
import { envoyerOtpEmail, modeEmail } from "./email";

/* --------------------------------- ثابت‌ها --------------------------------- */

export const DUREE_VALIDITE_S = 600; // ۱۰ دقیقه — اعتبار هر کد از لحظهٔ صدور
export const DELAI_RENVOI_S = 90; // فاصلهٔ حداقلی بین دو ارسال برای یک شماره
export const MAX_TENTATIVES = 5; // حداکثر تلاش برای وارد کردن هر کد
/** سقف ارسال برای هر شماره : حداکثر ۲ کد در هر پنجرهٔ ۳ دقیقه‌ای. */
export const MAX_ENVOIS_FENETRE = 2;
export const FENETRE_LIMITE_ENVOIS_S = 180; // ۳ دقیقه

/* --------------------------------- انواع داده --------------------------------- */

export type OtpBut = "login" | "download" | "profil";
/** کانال ارسال کد : پیامک (شمارهٔ موبایل) یا ایمیل. */
export type CanalOtp = "sms" | "email";
/** یک مخاطب شناسایی‌شده — شمارهٔ نرمال‌شده یا نشانی ایمیل. */
export type ContactOtp = { canal: CanalOtp; valeur: string };

/**یک کد در جریان — فقط اثر انگشتِ کد ذخیره می‌شود، نه خود کد. */
type CodeEnCours = {
  /** مخاطب نرمال‌شده (شمارهٔ 09… یا ایمیل) — نام قدیمی «telephone» حفظ نشد. */
  contact: string;
  canal: CanalOtp;
  but: OtpBut;
  empreinte: string;
  expireLe: number;
  envoyeLe: number;
  tentatives: number;
};

/**شمارهٔ موبایل تأییدشده — در پنل مدیریت نمایش داده می‌شود. */
export type TelephoneVerifie = {
  telephone: string;
  nom?: string;
  sources: OtpBut[];
  premierAcces: string;
  derniereAcces: string;
  verifications: number;
};

/* --------------------------------- نرمال‌سازی شماره --------------------------------- */

const CHIFFRES_FA = "۰۱۲۳۴۵۶۷۸۹";
const CHIFFRES_AR = "٠١٢٣٤٥٦٧٨٩";

/**
 * نرمال‌سازی شمارهٔ موبایل ایران به شکل 09xxxxxxxxx.
 * ورودی‌های پذیرفته‌شده: 09123456789، +989123456789، 00989123456789،
 * 989123456789، 9123456789، ۰۹۱۲… (ارقام فارسی/عربی)، با فاصله/خط تیره.
 * خروجی: شمارهٔ استاندارد یا null.
 */
export function normaliserTelephone(v: string | undefined | null): string | null {
  if (typeof v !== "string") return null;
  let s = "";
  for (const c of v.trim()) {
    const fa = CHIFFRES_FA.indexOf(c);
    const ar = CHIFFRES_AR.indexOf(c);
    if (fa >= 0) s += String(fa);
    else if (ar >= 0) s += String(ar);
    else s += c;
  }
  s = s.replace(/[\s\-().]/g, "");
  if (s.startsWith("+98")) s = "0" + s.slice(3);
  else if (s.startsWith("0098")) s = "0" + s.slice(4);
  else if (s.startsWith("98") && s.length >= 12) s = "0" + s.slice(2);
  else if (/^9\d{9}$/.test(s)) s = "0" + s;
  return /^09\d{9}$/.test(s) ? s : null;
}

/* --------------------------------- شناسایی مخاطب --------------------------------- */

const RE_EMAIL = /^[^\s@]{1,64}@[^\s@]{2,}\.[^\s@]{2,}$/;

/**
 * نرمال‌سازی نشانی ایمیل : حذف فاصله، حروف کوچک، سقف ۲۵۴ نویسه (RFC).
 * قصداً ساده و محافظه‌کار است — منطق کامل MIME دامنهٔ سرور ایمیل است.
 */
export function normaliserEmail(v: string | undefined | null): string | null {
  if (typeof v !== "string") return null;
  const s = v.trim().toLowerCase();
  if (s.length > 254 || !RE_EMAIL.test(s)) return null;
  return s;
}

/**
 * شناسایی خودکار مخاطب از ورودی آزاد کاربر :
 * اگر «@» داشت → ایمیل (کانال email)؛ وگرنه → شمارهٔ موبایل (کانال sms).
 * خروجی null یعنی هیچ‌کدام معتبر نبود.
 */
export function identifierContact(v: string | undefined | null): ContactOtp | null {
  if (typeof v !== "string") return null;
  const brut = v.trim();
  if (brut.includes("@")) {
    const email = normaliserEmail(brut);
    return email ? { canal: "email", valeur: email } : null;
  }
  const telephone = normaliserTelephone(brut);
  return telephone ? { canal: "sms", valeur: telephone } : null;
}

/* --------------------------------- ابزارهای داخلی --------------------------------- */

function secretOtp(): string {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 16) {
    throw new Error("AUTH_SECRET تنظیم نشده یا خیلی کوتاه است (حداقل ۱۶ نویسه).");
  }
  return s;
}

/**اثر انگشت کد — به مقصد و مخاطب گره خورده تا کدِ یک مقصد در مقصد دیگر کار نکند. */
function empreinteCode(but: OtpBut, contact: string, code: string): string {
  return crypto.createHmac("sha256", secretOtp()).update(`otp:${but}:${contact}:${code}`).digest("hex");
}

function genererCode(): string {
  // کد ۵ رقمی — مطابق قالب پیامک «کد ورود : xxxxx».
  return crypto.randomInt(10000, 100000).toString();
}

/* ---------------------- سقف ارسال : ۲ کد در هر ۳ دقیقه ---------------------- */

/* یادداشت اسکیما : ستون «telephone» جدول otp_envois نقش «کلید مخاطب» را
   دارد؛ از حمایت ایمیل، همان ستون مخاطبِ نرمال‌شده (شمارهٔ 09… یا ایمیل)
   را نگه می‌دارد. تغییر نام ستون = مهاجرتِ بی‌دلیل روی production؛
   آنچه مهم است یکتاییِ کلید است، نه واژه‌شناسی ستون. */

/**لایهٔ ناز خواندن تاریخچهٔ ارسال‌ها (فقط ارسال‌های موفق شمرده می‌شوند). */
async function lireEnvois(client: PoolClient, contact: string): Promise<number[]> {
  const r = await client.query<{ instants: (string | number)[] }>(
    "SELECT instants FROM otp_envois WHERE telephone = $1",
    [contact],
  );
  if (!r.rows.length) return [];
  const bruts: (string | number)[] = r.rows[0].instants || [];
  return bruts.map((x) => Number(x)).filter((t) => Number.isFinite(t));
}

function enregistrerEnvoi(client: PoolClient, contact: string, instant: number): Promise<void> {
  // نوشتن، ورودی‌های قدیمی‌تر از پنجره را هم می‌زُد تا جدول کوچک بماند.
  const limite = instant - FENETRE_LIMITE_ENVOIS_S * 1000;
  return client
    .query(
      "INSERT INTO otp_envois (telephone, instants) VALUES ($1, ARRAY[$2::bigint]) " +
        "ON CONFLICT (telephone) DO UPDATE SET instants = " +
        "(SELECT COALESCE(array_agg(t), ARRAY[]::bigint[]) FROM unnest(otp_envois.instants || EXCLUDED.instants) AS t WHERE t > $3)",
      [contact, instant, limite],
    )
    .then(() => undefined);
}

/**باقی‌ماندهٔ انتظار را به فارسی توصیف می‌کند («۴۵ ثانیه»، «حدود ۲ دقیقه»). */
function decrireAttente(secondes: number): string {
  const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
  if (secondes >= 90) return `حدود ${fa(Math.ceil(secondes / 60))} دقیقه`;
  if (secondes >= 60) return "یک دقیقه";
  return `${fa(secondes)} ثانیه`;
}

/* --------------------------------- ارسال کد --------------------------------- */

export type ResultatDemande =
  | { ok: true; expireEnS: number; renvoiApresS: number }
  | { ok: false; statut: number; erreur: string; attenteS?: number; code?: "SMS_NON_CONFIGURE" | "EMAIL_NON_CONFIGURE" };

/**
 * درخواست ارسال کد تأیید برای یک شمارهٔ موبایل یا نشانی ایمیل.
 *
 * جریان: شناسایی مخاطب (موبایل → پیامک / ایمیل → میل سرور) → محافظ حالت
 * production → [در یک تراکنش با قفل مشورتیِ همان مخاطب: بررسی سقف ۲/۳
 * دقیقه + فاصلهٔ ۹۰ ثانیه‌ای → تولید کد → ارسال → ذخیرهٔ اثر انگشت +
 * ثبت ارسال] → پاسخ.
 *
 * قفل مشورتی per-contact (pg_advisory_xact_lock) نقصِ TOCTOU را می‌بندد :
 * بدون آن، دو درخواست هم‌زمان هر دو از سقف‌ها می‌گذشتند و دو پیامک/ایمیل
 * می‌رفت. ارسال داخل تراکنش مانده چون زمانش کوتاه و کران‌دار است
 * (TIMEOUT ۱۰ ثانیه‌ای در هر دو سرویس) — و فقط تراکنشِ «همان مخاطب»
 * سریال می‌شود، نه بقیهٔ سیستم.
 * اگر ارسال شکست بخورد، کل تراکنش برمی‌گردد — کدِ قبلی معتبر می‌مانَد و
 * ارسال ناموفق در سقف سه‌دقیقه‌ای شمرده نمی‌شود (اتمیک).
 */
export async function demanderCode(contactBrut: string, but: OtpBut): Promise<ResultatDemande> {
  const identifie = identifierContact(contactBrut);
  if (!identifie) {
    return {
      ok: false,
      statut: 400,
      erreur: "شمارهٔ موبایل یا ایمیل معتبر نیست. نمونه: 09123456789 یا name@example.com",
    };
  }
  const { canal, valeur: contact } = identifie;

  const maintenant = Date.now();

  // محافظ حالت production : بدون پیکربندی، «موفق‌نماییِ» ارسال ممنوع است
  // (مانند حالت نمایشی پرداخت — بهتر است خطا ببینیم تا ورود ناامن).
  if (canal === "sms") {
    const devExplicite = (process.env.SMS_MODE || "").trim().toLowerCase() === "dev";
    if (modeSms() === "dev" && process.env.NODE_ENV === "production" && !devExplicite) {
      // علت دقیق برای ادمین در لاگ سرور (docker logs) — پیام کاربر عمومی است.
      console.error(
        "[otp] ارسال کد در production بدون پیکربندی پیامک رد شد — " +
          "SMS_MODE=live + MELLI_USERNAME/MELLI_PASSWORD لازم است " +
          "(یا موقتاً SMS_MODE=dev برای تست؛ کد فقط در لاگ سرور دیده می‌شود).",
      );
      return {
        ok: false,
        statut: 503,
        code: "SMS_NON_CONFIGURE",
        erreur:
          "ارسال کد پیامکی در حال حاضر فعال نیست؛ این مشکل به ورودی شما مربیت نیست. " +
          "لطفاً بعداً دوباره تلاش کنید یا با پشتیبانی تماس بگیرید.",
      };
    }
  } else {
    const devExplicite = (process.env.EMAIL_MODE || "").trim().toLowerCase() === "dev";
    if (modeEmail() === "dev" && process.env.NODE_ENV === "production" && !devExplicite) {
      console.error(
        "[otp] ارسال کد در production بدون پیکربندی ایمیل رد شد — " +
          "EMAIL_MODE=live + EMAIL_HOST/EMAIL_USER/EMAIL_PASS لازم است " +
          "(یا موقتاً EMAIL_MODE=dev برای تست؛ کد فقط در لاگ سرور دیده می‌شود).",
      );
      return {
        ok: false,
        statut: 503,
        code: "EMAIL_NON_CONFIGURE",
        erreur:
          "ارسال کد ایمیلی در حال حاضر فعال نیست؛ این مشکل به ورودی شما مربیت نیست. " +
          "لطفاً بعداً دوباره تلاش کنید یا با پشتیبانی تماس بگیرید.",
      };
    }
  }

  const cle = `${but}:${contact}`;
  const code = genererCode();
  const libelle = but === "login" ? "کد ورود" : "کد تأیید";

  return avecTransaction(async (client) => {
    // سریال‌سازی درخواست‌های هم‌زمان برای «همین مخاطب» — بذر ثابت و مستقل
    // از قفلِ DDL (941842011 در lib/db.ts).
    await client.query("SELECT pg_advisory_xact_lock(hashtextextended($1, 4242))", [contact]);

    // ۱) سقف ارسال: حداکثر ۲ کد در هر پنجرهٔ ۳ دقیقه‌ای برای این مخاطب
    //    (فقط ارسال‌های موفق — در همهٔ مقصدها: ورود و دانلود).
    const fenetre = (await lireEnvois(client, contact)).filter(
      (t) => typeof t === "number" && t > maintenant - FENETRE_LIMITE_ENVOIS_S * 1000,
    );
    if (fenetre.length >= MAX_ENVOIS_FENETRE) {
      const attenteS = Math.max(
        1,
        Math.ceil((fenetre[0] + FENETRE_LIMITE_ENVOIS_S * 1000 - maintenant) / 1000),
      );
      return {
        ok: false as const,
        statut: 429,
        erreur:
          `شما از حد مجاز درخواست کد گذشته‌اید: در سه دقیقهٔ گذشته دو کد برای این ${canal === "email" ? "نشانی ایمیل" : "شماره"} ارسال شده است. ` +
          `لطفاً ${decrireAttente(attenteS)} صبر کنید و بعد کد جدید درخواست دهید.`,
        attenteS,
      };
    }

    // ۲) فاصلهٔ حداقلی ۹۰ ثانیه‌ای بین دو ارسال برای یک مخاطب.
    const lignesCode = await client.query<{ doc: CodeEnCours }>(
      "SELECT doc FROM otp_codes WHERE cle = $1",
      [cle],
    );
    const existant = lignesCode.rows.length ? (lignesCode.rows[0].doc as CodeEnCours) : null;
    if (existant && maintenant - existant.envoyeLe < DELAI_RENVOI_S * 1000) {
      return {
        ok: false as const,
        statut: 429,
        erreur: "کد تأیید همین حالا ارسال شده است؛ کمی صبر کنید.",
        attenteS: Math.ceil((existant.envoyeLe + DELAI_RENVOI_S * 1000 - maintenant) / 1000),
      };
    }

    const envoi =
      canal === "email"
        ? await envoyerOtpEmail(contact, code, libelle)
        : await envoyerOtpSms(contact, code, libelle);
    if (!envoi.ok) {
      // برمی‌گردیم → ROLLBACK خودکار : ارسال ناموفق در هیچ سقفی شمرده نمی‌شود.
      return { ok: false as const, statut: 502, erreur: envoi.erreur || "ارسال کد ممکن نشد؛ دوباره تلاش کنید." };
    }

    const expireLe = maintenant + DUREE_VALIDITE_S * 1000;
    const codeEnCours: CodeEnCours = {
      contact,
      canal,
      but,
      empreinte: empreinteCode(but, contact, code),
      expireLe,
      envoyeLe: maintenant,
      tentatives: 0,
    };
    // کدهای منقضی در همان نوشتن پاک می‌شوند تا جدول کوچک بماند.
    await client.query("DELETE FROM otp_codes WHERE expire_le <= $1", [maintenant]);
    await client.query(
      "INSERT INTO otp_codes (cle, expire_le, envoye_le, tentatives, doc) VALUES ($1, $2, $3, 0, $4) " +
        "ON CONFLICT (cle) DO UPDATE SET expire_le = $2, envoye_le = $3, tentatives = 0, doc = $4",
      [cle, expireLe, maintenant, codeEnCours],
    );

    // ارسال موفق در سقف سه‌دقیقه‌ای ثبت می‌شود.
    await enregistrerEnvoi(client, contact, maintenant);

    // زمان واقعی تا مجاز شدن درخواست بعدی: بزرگ‌ترینِ فاصلهٔ ۹۰ ثانیه‌ای و
    // لحظهٔ آزاد شدن پنجرهٔ سقف (اگر همین ارسال، دومین کدِ پنجره بود).
    const apres = [...fenetre, maintenant];
    const attenteCap =
      apres.length >= MAX_ENVOIS_FENETRE
        ? Math.ceil((apres[0] + FENETRE_LIMITE_ENVOIS_S * 1000 - maintenant) / 1000)
        : 0;
    return {
      ok: true as const,
      expireEnS: DUREE_VALIDITE_S,
      renvoiApresS: Math.max(DELAI_RENVOI_S, attenteCap, 1),
    };
  });
}

/* --------------------------------- تأیید کد --------------------------------- */

export type ResultatVerification =
  | { ok: true; contact: string; canal: CanalOtp }
  | { ok: false; statut: number; erreur: string; tentativesRestantes?: number };

/**
 * تأیید کد واردشده. در صورت موفقیت: کد حذف و — برای کانال پیامک — شماره
 * در فهرست شماره‌های تأییدشده ثبت می‌شود (نمایش در پنل مدیریت + همگام‌سازی
 * دفترچه تلفن). کل چرخه در یک تراکنش با قفل ردیف — دو تأیید هم‌زمان روی
 * یک کد ممکن نیست.
 */
export async function verifierCode(
  contactBrut: string,
  codeBrut: string,
  but: OtpBut,
  nom?: string,
): Promise<ResultatVerification> {
  const identifie = identifierContact(contactBrut);
  if (!identifie) {
    return { ok: false, statut: 400, erreur: "شمارهٔ موبایل یا ایمیل معتبر نیست." };
  }
  const { canal, valeur: contact } = identifie;

  const code = (typeof codeBrut === "string" ? codeBrut : "").replace(/\D/g, "");
  if (code.length !== 5) return { ok: false, statut: 400, erreur: "کد تأیید باید ۵ رقم باشد." };

  const cle = `${but}:${contact}`;
  const maintenant = Date.now();

  const resultat = await avecTransaction(async (client) => {
    const r = await client.query(
      "SELECT doc, tentatives, expire_le FROM otp_codes WHERE cle = $1 FOR UPDATE",
      [cle],
    );
    if (!r.rows.length) {
      return { ok: false as const, statut: 400, erreur: "کدی برای این مخاطب یافت نشد یا منقضی شده است؛ دوباره درخواست کنید." };
    }
    const enCours = r.rows[0].doc as CodeEnCours;
    const expireLe = Number(r.rows[0].expire_le);
    const tentativesActuelles = Number(r.rows[0].tentatives);

    if (expireLe <= maintenant) {
      await client.query("DELETE FROM otp_codes WHERE cle = $1", [cle]);
      return { ok: false as const, statut: 400, erreur: "کدی برای این مخاطب یافت نشد یا منقضی شده است؛ دوباره درخواست کنید." };
    }
    if (tentativesActuelles >= MAX_TENTATIVES) {
      await client.query("DELETE FROM otp_codes WHERE cle = $1", [cle]);
      return { ok: false as const, statut: 429, erreur: "تلاش‌های ناموفق بیش از حد مجاز است؛ کد جدید درخواست کنید." };
    }

    // empreinte ذخیره‌شده قدیمی/جدید فرقی ندارد — فقط اثر انگشت مقایسه می‌شود.
    const calculee = Buffer.from(empreinteCode(but, contact, code));
    const attendue = Buffer.from(enCours.empreinte);
    const bon = calculee.length === attendue.length && crypto.timingSafeEqual(calculee, attendue);

    if (!bon) {
      const tentatives = tentativesActuelles + 1;
      if (tentatives >= MAX_TENTATIVES) {
        await client.query("DELETE FROM otp_codes WHERE cle = $1", [cle]);
      } else {
        await client.query("UPDATE otp_codes SET tentatives = $2 WHERE cle = $1", [cle, tentatives]);
      }
      return {
        ok: false as const,
        statut: 400,
        erreur: "کد واردشده صحیح نیست.",
        tentativesRestantes: Math.max(0, MAX_TENTATIVES - tentatives),
      };
    }

    // موفق: کد مصرف می‌شود (یک‌بارمصرف).
    await client.query("DELETE FROM otp_codes WHERE cle = $1", [cle]);
    return { ok: true as const, contact, canal };
  });

  // ثبت «شمارهٔ تأییدشده» فقط برای کانال پیامک (پنل شماره‌ها + دفترچهٔ
  // ملی‌پیامک). ایمیل‌های تأییدشده از طریق خودِ حساب‌ها (جدول comptes)
  // قابل پیگیری‌اند — جدول جدا برای آن‌ها فعلاً افزوده نشد.
  if (resultat.ok && canal === "sms") {
    await enregistrerTelephoneVerifie(contact, but, nom);
  }
  return resultat;
}

/* --------------------------------- شماره‌های تأییدشده --------------------------------- */

async function enregistrerTelephoneVerifie(telephone: string, but: OtpBut, nom?: string): Promise<void> {
  await avecTransaction(async (client) => {
    const r = await client.query(
      "SELECT doc FROM telephones_verifies WHERE telephone = $1 FOR UPDATE",
      [telephone],
    );
    const maintenant = new Date().toISOString();
    if (r.rows.length) {
      const t = r.rows[0].doc as TelephoneVerifie;
      t.derniereAcces = maintenant;
      t.verifications += 1;
      if (nom && !t.nom) t.nom = nom;
      if (!t.sources.includes(but)) t.sources.push(but);
      await client.query("UPDATE telephones_verifies SET doc = $2 WHERE telephone = $1", [
        telephone,
        t,
      ]);
    } else {
      const t: TelephoneVerifie = {
        telephone,
        nom: nom || undefined,
        sources: [but],
        premierAcces: maintenant,
        derniereAcces: maintenant,
        verifications: 1,
      };
      await client.query("INSERT INTO telephones_verifies (telephone, doc) VALUES ($1, $2)", [
        telephone,
        t,
      ]);
    }
  });

  // همگام‌سازی دفترچه تلفن پنل — اختیاری و غیرمسدودکننده (خطایش فقط لاگ می‌شود).
  const groupes = groupesConfigures();
  const groupe = but === "login" ? groupes.login : groupes.leads;
  if (groupe) {
    void ajouterContactRepertoire({ mobile: telephone, nom, groupId: groupe }).catch((e) => {
      console.error("[otp] همگام‌سازی دفترچه تلفن ملی پیامک شکست خورد :", e instanceof Error ? e.message : e);
    });
  }
}

/**فهرست شماره‌های تأییدشده — برای پنل مدیریت. */
export async function lireTelephonesVerifies(): Promise<TelephoneVerifie[]> {
  const lignes = await query<{ doc: TelephoneVerifie }>(
    "SELECT doc FROM telephones_verifies ORDER BY doc->>'derniereAcces' DESC",
  );
  return lignes
    .map((l) => l.doc)
    .filter((t) => t && typeof t === "object" && typeof t.telephone === "string");
}

/**آمار کوتاه برای سربرگ صفحهٔ مدیریت. */
export async function statistiquesTelephones(): Promise<{ total: number; login: number; download: number }> {
  const liste = await lireTelephonesVerifies();
  return {
    total: liste.length,
    login: liste.filter((t) => t.sources.includes("login")).length,
    download: liste.filter((t) => t.sources.includes("download")).length,
  };
}

/* --------------------- نشست کوتاهِ دانلود منابع رایگان --------------------- */

/**
 * پس از تأیید مخاطب (موبایل یا ایمیل) با کد یک‌بارمصرف (but="download")،
 * یک کوکی کوتاه‌مدت و امضاشده صادر می‌شود تا مسیر دانلود بتواند مطمئن
 * باشد درخواست از کاربری می‌آید که مخاطبش را همین حالا تأیید کرده —
 * بدون نیاز به حساب کاربری.
 */
export const NOM_COOKIE_TELECHARGEMENT = "otp_dl";
export const DUREE_TELECHARGEMENT_S = 30 * 60; // ۳۰ دقیقه اعتبار

function signerTelechargement(charge: string): string {
  return crypto.createHmac("sha256", secretOtp()).update("otpdl:" + charge).digest("base64url");
}

/**صدور نشست کوتاه دانلود برای یک مخاطبِ (موبایل/ایمیل) تأییدشده. */
export function creerJetonTelechargement(contact: string): string {
  const charge = Buffer.from(
    JSON.stringify({ t: contact, e: Date.now() + DUREE_TELECHARGEMENT_S * 1000 }),
  ).toString("base64url");
  return charge + "." + signerTelechargement(charge);
}

/**بررسی نشست دانلود — مخاطبِ (موبایل/ایمیل) تأییدشده را برمی‌گرداند یا null. */
export function verifierJetonTelechargement(jeton: string | undefined | null): string | null {
  if (!jeton) return null;
  const parties = jeton.split(".");
  if (parties.length !== 2) return null;
  const [charge, sig] = parties;
  const attendue = signerTelechargement(charge);
  const a = Buffer.from(attendue);
  const b = Buffer.from(sig);
  if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
  try {
    const o = JSON.parse(Buffer.from(charge, "base64url").toString("utf8")) as { t?: unknown; e?: unknown };
    if (typeof o.t !== "string" || typeof o.e !== "number" || o.e < Date.now()) return null;
    return o.t;
  } catch {
    return null;
  }
}
