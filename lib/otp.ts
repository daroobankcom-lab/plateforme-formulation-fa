// lib/otp.ts — هستهٔ سیستم کد یک‌بارمصرف (OTP)
//
// وظایف این ماژول :
//  • نرمال‌سازی شمارهٔ موبایل ایران (۰۹…، +989…، 00989…، ارقام فارسی/عربی) ;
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
// مقصدهای (but) کد : "login" (ورود/ثبت‌نام) و "download" (دریافت منابع رایگان).
// کدِ مقصدِ «دانلود» هرگز برای «ورود» پذیرفته نمی‌شود (و برعکس).

import crypto from "node:crypto";
import { query, avecTransaction, type PoolClient } from "./db";
import { envoyerOtpSms, ajouterContactRepertoire, modeSms, groupesConfigures } from "./sms";

/* --------------------------------- ثابت‌ها --------------------------------- */

export const DUREE_VALIDITE_S = 600; // ۱۰ دقیقه — اعتبار هر کد از لحظهٔ صدور
export const DELAI_RENVOI_S = 90; // فاصلهٔ حداقلی بین دو ارسال برای یک شماره
export const MAX_TENTATIVES = 5; // حداکثر تلاش برای وارد کردن هر کد
/** سقف ارسال برای هر شماره : حداکثر ۲ کد در هر پنجرهٔ ۳ دقیقه‌ای. */
export const MAX_ENVOIS_FENETRE = 2;
export const FENETRE_LIMITE_ENVOIS_S = 180; // ۳ دقیقه

/* --------------------------------- انواع داده --------------------------------- */

export type OtpBut = "login" | "download";

/**یک کد در جریان — فقط اثر انگشتِ کد ذخیره می‌شود، نه خود کد. */
type CodeEnCours = {
  telephone: string;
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

/* --------------------------------- ابزارهای داخلی --------------------------------- */

function secretOtp(): string {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 16) {
    throw new Error("AUTH_SECRET تنظیم نشده یا خیلی کوتاه است (حداقل ۱۶ نویسه).");
  }
  return s;
}

/**اثر انگشت کد — به مقصد و شماره گره خورده تا کدِ یک مقصد در مقصد دیگر کار نکند. */
function empreinteCode(but: OtpBut, telephone: string, code: string): string {
  return crypto.createHmac("sha256", secretOtp()).update(`otp:${but}:${telephone}:${code}`).digest("hex");
}

function genererCode(): string {
  // کد ۵ رقمی — مطابق قالب پیامک «کد ورود : xxxxx».
  return crypto.randomInt(10000, 100000).toString();
}

/* ---------------------- سقف ارسال : ۲ کد در هر ۳ دقیقه ---------------------- */

/**لایهٔ ناز خواندن تاریخچهٔ ارسال‌ها (فقط ارسال‌های موفق شمرده می‌شوند). */
async function lireEnvois(client: PoolClient, telephone: string): Promise<number[]> {
  const r = await client.query<{ instants: (string | number)[] }>(
    "SELECT instants FROM otp_envois WHERE telephone = $1",
    [telephone],
  );
  if (!r.rows.length) return [];
  const bruts: (string | number)[] = r.rows[0].instants || [];
  return bruts.map((x) => Number(x)).filter((t) => Number.isFinite(t));
}

function enregistrerEnvoi(client: PoolClient, telephone: string, instant: number): Promise<void> {
  // نوشتن، ورودی‌های قدیمی‌تر از پنجره را هم می‌زُد تا جدول کوچک بماند.
  const limite = instant - FENETRE_LIMITE_ENVOIS_S * 1000;
  return client
    .query(
      "INSERT INTO otp_envois (telephone, instants) VALUES ($1, ARRAY[$2::bigint]) " +
        "ON CONFLICT (telephone) DO UPDATE SET instants = " +
        "(SELECT COALESCE(array_agg(t), ARRAY[]::bigint[]) FROM unnest(otp_envois.instants || EXCLUDED.instants) AS t WHERE t > $3)",
      [telephone, instant, limite],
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
  | { ok: false; statut: number; erreur: string; attenteS?: number; code?: "SMS_NON_CONFIGURE" };

/**
 * درخواست ارسال کد تأیید برای یک شماره.
 *
 * جریان: نرمال‌سازی → محافظ حالت production → [در یک تراکنش با قفل مشورتیِ
 * همان شماره: بررسی سقف ۲/۳ دقیقه + فاصلهٔ ۹۰ ثانیه‌ای → تولید کد → ارسال
 * پیامک → ذخیرهٔ اثر انگشت + ثبت ارسال] → پاسخ.
 *
 * قفل مشورتی per-phone (pg_advisory_xact_lock) نقصِ TOCTOU را می‌بندد :
 * بدون آن، دو درخواست هم‌زمان هر دو از سقف‌ها می‌گذشتند و دو پیامک
 * می‌رفت. ارسال پیامک داخل تراکنش مانده چون زمانش کوتاه و کران‌دار است
 * (AbortController با TIMEOUT_MS) — و فقط تراکنشِ «همان شماره» سریال
 * می‌شود، نه بقیهٔ سیستم.
 * اگر ارسال پیامک شکست بخورد، کل تراکنش برمی‌گردد — کدِ قبلی معتبر
 * می‌مانَد و ارسال ناموفق در سقف سه‌دقیقه‌ای شمرده نمی‌شود (رفتار قبل
 * حفظ شده، حالا به‌صورت اتمیک).
 */
export async function demanderCode(telephoneBrut: string, but: OtpBut): Promise<ResultatDemande> {
  const telephone = normaliserTelephone(telephoneBrut);
  if (!telephone) return { ok: false, statut: 400, erreur: "شمارهٔ موبایل معتبر نیست. نمونه: 09123456789" };

  const maintenant = Date.now();

  // محافظ حالت production : بدون پیکربندی، «موفق‌نماییِ» ارسال ممنوع است
  // (مانند حالت نمایشی پرداخت — بهتر است خطا ببینیم تا ورود ناامن).
  const devExplicite = (process.env.SMS_MODE || "").trim().toLowerCase() === "dev";
  if (modeSms() === "dev" && process.env.NODE_ENV === "production" && !devExplicite) {
    // علت دقیق برای ادمین در لاگ سرور (docker logs) — پیام کاربر عمومی است.
    console.error(
      "[otp] ارسال کد در production بدون پیکربندی پیامک رد شد — " +
        "SMS_MODE=live + MELLI_USERNAME/MELLI_PASSWORD/MELLI_FROM لازم است " +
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

  const cle = `${but}:${telephone}`;
  const code = genererCode();

  return avecTransaction(async (client) => {
    // سریال‌سازی درخواست‌های هم‌زمان برای «همین شماره» — بذر ثابت و مستقل
    // از قفلِ DDL (941842011 در lib/db.ts).
    await client.query("SELECT pg_advisory_xact_lock(hashtextextended($1, 4242))", [telephone]);

    // ۱) سقف ارسال: حداکثر ۲ کد در هر پنجرهٔ ۳ دقیقه‌ای برای این شماره
    //    (فقط ارسال‌های موفق — در همهٔ مقصدها: ورود و دانلود).
    const fenetre = (await lireEnvois(client, telephone)).filter(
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
          `شما از حد مجاز درخواست کد گذشته‌اید: در سه دقیقهٔ گذشته دو کد برای این شماره ارسال شده است. ` +
          `لطفاً ${decrireAttente(attenteS)} صبر کنید و بعد کد جدید درخواست دهید.`,
        attenteS,
      };
    }

    // ۲) فاصلهٔ حداقلی ۹۰ ثانیه‌ای بین دو ارسال برای یک شماره.
    const lignesCode = await client.query<{ doc: CodeEnCours }>(
      "SELECT doc FROM otp_codes WHERE cle = $1",
      [cle],
    );
    const existant = lignesCode.rows.length ? lignesCode.rows[0].doc : null;
    if (existant && maintenant - existant.envoyeLe < DELAI_RENVOI_S * 1000) {
      return {
        ok: false as const,
        statut: 429,
        erreur: "کد تأیید همین حالا برای این شماره ارسال شده است؛ کمی صبر کنید.",
        attenteS: Math.ceil((existant.envoyeLe + DELAI_RENVOI_S * 1000 - maintenant) / 1000),
      };
    }

    const envoi = await envoyerOtpSms(telephone, code, but === "login" ? "کد ورود" : "کد تأیید");
    if (!envoi.ok) {
      // برمی‌گردیم → ROLLBACK خودکار : ارسال ناموفق در هیچ سقفی شمرده نمی‌شود.
      return { ok: false as const, statut: 502, erreur: envoi.erreur || "ارسال پیامک ممکن نشد؛ دوباره تلاش کنید." };
    }

    const expireLe = maintenant + DUREE_VALIDITE_S * 1000;
    const codeEnCours: CodeEnCours = {
      telephone,
      but,
      empreinte: empreinteCode(but, telephone, code),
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
    await enregistrerEnvoi(client, telephone, maintenant);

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
  | { ok: true; telephone: string }
  | { ok: false; statut: number; erreur: string; tentativesRestantes?: number };

/**
 * تأیید کد واردشده. در صورت موفقیت: کد حذف و شماره در فهرست شماره‌های
 * تأییدشده ثبت می‌شود (نمایش در پنل مدیریت + همگام‌سازی دفترچه تلفن پنل).
 * کل چرخه در یک تراکنش با قفل ردیف — دو تأیید هم‌زمان روی یک کد ممکن نیست.
 */
export async function verifierCode(
  telephoneBrut: string,
  codeBrut: string,
  but: OtpBut,
  nom?: string,
): Promise<ResultatVerification> {
  const telephone = normaliserTelephone(telephoneBrut);
  if (!telephone) return { ok: false, statut: 400, erreur: "شمارهٔ موبایل معتبر نیست." };

  const code = (typeof codeBrut === "string" ? codeBrut : "").replace(/\D/g, "");
  if (code.length !== 5) return { ok: false, statut: 400, erreur: "کد تأیید باید ۵ رقم باشد." };

  const cle = `${but}:${telephone}`;
  const maintenant = Date.now();

  const resultat = await avecTransaction(async (client) => {
    const r = await client.query(
      "SELECT doc, tentatives, expire_le FROM otp_codes WHERE cle = $1 FOR UPDATE",
      [cle],
    );
    if (!r.rows.length) {
      return { ok: false as const, statut: 400, erreur: "کدی برای این شماره یافت نشد یا منقضی شده است؛ دوباره درخواست کنید." };
    }
    const enCours = r.rows[0].doc as CodeEnCours;
    const expireLe = Number(r.rows[0].expire_le);
    const tentativesActuelles = Number(r.rows[0].tentatives);

    if (expireLe <= maintenant) {
      await client.query("DELETE FROM otp_codes WHERE cle = $1", [cle]);
      return { ok: false as const, statut: 400, erreur: "کدی برای این شماره یافت نشد یا منقضی شده است؛ دوباره درخواست کنید." };
    }
    if (tentativesActuelles >= MAX_TENTATIVES) {
      await client.query("DELETE FROM otp_codes WHERE cle = $1", [cle]);
      return { ok: false as const, statut: 429, erreur: "تلاش‌های ناموفق بیش از حد مجاز است؛ کد جدید درخواست کنید." };
    }

    const calculee = Buffer.from(empreinteCode(but, telephone, code));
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
    return { ok: true as const, telephone };
  });

  if (resultat.ok) {
    await enregistrerTelephoneVerifie(telephone, but, nom);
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
 * پس از تأیید شماره با کد پیامکی (but="download")، یک کوکی کوتاه‌مدت و
 * امضاشده صادر می‌شود تا مسیر دانلود بتواند مطمئن باشد درخواست از کاربری
 * می‌آید که شماره‌اش را همین حالا تأیید کرده — بدون نیاز به حساب کاربری.
 */
export const NOM_COOKIE_TELECHARGEMENT = "otp_dl";
export const DUREE_TELECHARGEMENT_S = 30 * 60; // ۳۰ دقیقه اعتبار

function signerTelechargement(charge: string): string {
  return crypto.createHmac("sha256", secretOtp()).update("otpdl:" + charge).digest("base64url");
}

/**صدور نشست کوتاه دانلود برای یک شمارهٔ تأییدشده. */
export function creerJetonTelechargement(telephone: string): string {
  const charge = Buffer.from(
    JSON.stringify({ t: telephone, e: Date.now() + DUREE_TELECHARGEMENT_S * 1000 }),
  ).toString("base64url");
  return charge + "." + signerTelechargement(charge);
}

/**بررسی نشست دانلود — شمارهٔ تأییدشده را برمی‌گرداند یا null. */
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
