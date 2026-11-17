// lib/otp.ts — هستهٔ سیستم کد یک‌بارمصرف (OTP)
//
// وظایف این ماژول (بدون وابستگی خارجی) :
//  • نرمال‌سازی شمارهٔ موبایل ایران (۰۹…، +989…، 00989…، ارقام فارسی/عربی) ;
//  • تولید کد ۵ رقمی با مولد رمزنگاری‌امن (crypto.randomInt) ;
//  • ذخیرهٔ «اثر انگشتِ» کد با HMAC-SHA256 — کد خام هرگز روی دیسک نمی‌ماند ;
//  • اعتبار ۱۰ دقیقه، فاصلهٔ ۹۰ ثانیه‌ای بین دو ارسال، حداکثر ۵ تلاش برای
//    هر کد و سقف ۲ ارسال موفق در هر ۳ دقیقه برای هر شماره ;
//  • ثبت شماره‌های تأییدشده در data/phones.json (نمایش در پنل مدیریت) و
//    همگام‌سازی اختیاری و غیرمسدودکننده با دفترچه تلفن ملی پیامک.
//
// مقصدهای (but) کد : "login" (ورود/ثبت‌نام) و "download" (دریافت منابع رایگان).
// کدِ مقصدِ «دانلود» هرگز برای «ورود» پذیرفته نمی‌شود (و برعکس).

import crypto from "node:crypto";
import { lireJson, modifierJson } from "./store";
import { envoyerOtpSms, ajouterContactRepertoire, modeSms, groupesConfigures } from "./sms";

/* --------------------------------- ثابت‌ها --------------------------------- */

export const DUREE_VALIDITE_S = 600; // ۱۰ دقیقه — اعتبار هر کد از لحظهٔ صدور
export const DELAI_RENVOI_S = 90; // فاصلهٔ حداقلی بین دو ارسال برای یک شماره
export const MAX_TENTATIVES = 5; // حداکثر تلاش برای وارد کردن هر کد
/** سقف ارسال برای هر شماره : حداکثر ۲ کد در هر پنجرهٔ ۳ دقیقه‌ای. */
export const MAX_ENVOIS_FENETRE = 2;
export const FENETRE_LIMITE_ENVOIS_S = 180; // ۳ دقیقه

const FICHIER_CODES = "otp-codes.json";
const FICHIER_TELEPHONES = "phones.json";
/** تاریخچهٔ ارسال‌های موفق (به میلی‌ثانیه) — برای سقف ۲ کد / ۳ دقیقه. */
const FICHIER_ENVOIS = "otp-envois.json";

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

/**لایهٔ ناز خواندن/نوشتن تاریخچهٔ ارسال‌ها (فقط ارسال‌های موفق شمرده می‌شوند). */
function lireEnvois(): Record<string, number[]> {
  const l = lireJson<Record<string, number[]>>(FICHIER_ENVOIS, {});
  return l && typeof l === "object" ? l : {};
}

function enregistrerEnvoi(telephone: string, instant: number): void {
  modifierJson<Record<string, number[]>>(FICHIER_ENVOIS, {}, (actuel) => {
    const limites = instant - FENETRE_LIMITE_ENVOIS_S * 1000;
    const copie: Record<string, number[]> = {};
    for (const [tel, instants] of Object.entries(actuel)) {
      if (!Array.isArray(instants)) continue;
      const propres = instants.filter((t) => typeof t === "number" && t > limites);
      if (propres.length) copie[tel] = propres;
    }
    copie[telephone] = [...(copie[telephone] || []), instant];
    return copie;
  });
}

/**باقی‌ماندهٔ انتظار را به فارسی توصیف می‌کند («۴۵ ثانیه»، «حدود ۲ دقیقه»). */
function decrireAttente(secondes: number): string {
  const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);
  if (secondes >= 90) return `حدود ${fa(Math.ceil(secondes / 60))} دقیقه`;
  if (secondes >= 60) return "یک دقیقه";
  return `${fa(secondes)} ثانیه`;
}

function lireCodes(): Record<string, CodeEnCours> {
  const l = lireJson<Record<string, CodeEnCours>>(FICHIER_CODES, {});
  return l && typeof l === "object" ? l : {};
}

function supprimerCode(cle: string): void {
  modifierJson<Record<string, CodeEnCours>>(FICHIER_CODES, {}, (actuel) => {
    const copie = { ...actuel };
    delete copie[cle];
    return copie;
  });
}

/* --------------------------------- ارسال کد --------------------------------- */

export type ResultatDemande =
  | { ok: true; expireEnS: number; renvoiApresS: number }
  | { ok: false; statut: number; erreur: string; attenteS?: number };

/**
 * درخواست ارسال کد تأیید برای یک شماره.
 *
 * جریان: نرمال‌سازی → بررسی سقف (۲ ارسال موفق در ۳ دقیقه) → بررسی فاصلهٔ
 * ۹۰ ثانیه‌ای → تولید کد ۵ رقمی → ارسال پیامک با متن ثابت برند
 * («زیبولوژی / کد ورود : …») → ذخیرهٔ اثر انگشت با انقضای ۱۰ دقیقه.
 * اگر ارسال پیامک شکست بخورد، کدِ قبلی معتبر باقی می‌ماند و ارسال ناموفق
 * در سقف سه‌دقیقه‌ای شمرده نمی‌شود.
 */
export async function demanderCode(telephoneBrut: string, but: OtpBut): Promise<ResultatDemande> {
  const telephone = normaliserTelephone(telephoneBrut);
  if (!telephone) return { ok: false, statut: 400, erreur: "شمارهٔ موبایل معتبر نیست. نمونه: 09123456789" };

  const maintenant = Date.now();

  // ۱) سقف ارسال: حداکثر ۲ کد در هر پنجرهٔ ۳ دقیقه‌ای برای این شماره
  //    (فقط ارسال‌های موفق — در همهٔ مقصدها: ورود و دانلود).
  const fenetre = (lireEnvois()[telephone] || []).filter(
    (t) => typeof t === "number" && t > maintenant - FENETRE_LIMITE_ENVOIS_S * 1000,
  );
  if (fenetre.length >= MAX_ENVOIS_FENETRE) {
    const attenteS = Math.max(
      1,
      Math.ceil((fenetre[0] + FENETRE_LIMITE_ENVOIS_S * 1000 - maintenant) / 1000),
    );
    return {
      ok: false,
      statut: 429,
      erreur:
        `شما از حد مجاز درخواست کد گذشته‌اید: در سه دقیقهٔ گذشته دو کد برای این شماره ارسال شده است. ` +
        `لطفاً ${decrireAttente(attenteS)} صبر کنید و بعد کد جدید درخواست دهید.`,
      attenteS,
    };
  }

  // ۲) فاصلهٔ حداقلی ۹۰ ثانیه‌ای بین دو ارسال برای یک شماره.
  const cle = `${but}:${telephone}`;
  const existant = lireCodes()[cle];
  if (existant && maintenant - existant.envoyeLe < DELAI_RENVOI_S * 1000) {
    return {
      ok: false,
      statut: 429,
      erreur: "کد تأیید همین حالا برای این شماره ارسال شده است؛ کمی صبر کنید.",
      attenteS: Math.ceil((existant.envoyeLe + DELAI_RENVOI_S * 1000 - maintenant) / 1000),
    };
  }

  // محافظ حالت production : بدون پیکربندی، «موفق‌نماییِ» ارسال ممنوع است
  // (مانند حالت نمایشی پرداخت — بهتر است خطا ببینیم تا ورود ناامن).
  const devExplicite = (process.env.SMS_MODE || "").trim().toLowerCase() === "dev";
  if (modeSms() === "dev" && process.env.NODE_ENV === "production" && !devExplicite) {
    return {
      ok: false,
      statut: 500,
      erreur: "پیکربندی پیامک ناقص است: در production باید SMS_MODE=live و شناسه‌های ملی پیامک تنظیم شوند.",
    };
  }

  const code = genererCode();
  const envoi = await envoyerOtpSms(telephone, code, but === "login" ? "کد ورود" : "کد تأیید");
  if (!envoi.ok) {
    return { ok: false, statut: 502, erreur: envoi.erreur || "ارسال پیامک ممکن نشد؛ دوباره تلاش کنید." };
  }

  modifierJson<Record<string, CodeEnCours>>(FICHIER_CODES, {}, (actuel) => {
    // کدهای منقضی در همان نوشتن پاک می‌شوند تا فایل کوچک بماند.
    const propres: Record<string, CodeEnCours> = {};
    for (const [k, v] of Object.entries(actuel)) {
      if (v && v.expireLe > maintenant) propres[k] = v;
    }
    propres[cle] = {
      telephone,
      but,
      empreinte: empreinteCode(but, telephone, code),
      expireLe: maintenant + DUREE_VALIDITE_S * 1000,
      envoyeLe: maintenant,
      tentatives: 0,
    };
    return propres;
  });

  // ارسال موفق در سقف سه‌دقیقه‌ای ثبت می‌شود.
  enregistrerEnvoi(telephone, maintenant);

  // زمان واقعی تا مجاز شدن درخواست بعدی: بزرگ‌ترینِ فاصلهٔ ۹۰ ثانیه‌ای و
  // لحظهٔ آزاد شدن پنجرهٔ سقف (اگر همین ارسال، دومین کدِ پنجره بود).
  const apres = [...fenetre, maintenant];
  const attenteCap =
    apres.length >= MAX_ENVOIS_FENETRE
      ? Math.ceil((apres[0] + FENETRE_LIMITE_ENVOIS_S * 1000 - maintenant) / 1000)
      : 0;
  return {
    ok: true,
    expireEnS: DUREE_VALIDITE_S,
    renvoiApresS: Math.max(DELAI_RENVOI_S, attenteCap, 1),
  };
}

/* --------------------------------- تأیید کد --------------------------------- */

export type ResultatVerification =
  | { ok: true; telephone: string }
  | { ok: false; statut: number; erreur: string; tentativesRestantes?: number };

/**
 * تأیید کد واردشده. در صورت موفقیت: کد حذف و شماره در فهرست شماره‌های
 * تأییدشده ثبت می‌شود (نمایش در پنل مدیریت + همگام‌سازی دفترچه تلفن پنل).
 */
export function verifierCode(telephoneBrut: string, codeBrut: string, but: OtpBut, nom?: string): ResultatVerification {
  const telephone = normaliserTelephone(telephoneBrut);
  if (!telephone) return { ok: false, statut: 400, erreur: "شمارهٔ موبایل معتبر نیست." };

  const code = (typeof codeBrut === "string" ? codeBrut : "").replace(/\D/g, "");
  if (code.length !== 5) return { ok: false, statut: 400, erreur: "کد تأیید باید ۵ رقم باشد." };

  const cle = `${but}:${telephone}`;
  const enCours = lireCodes()[cle];
  const maintenant = Date.now();
  if (!enCours || enCours.expireLe <= maintenant) {
    if (enCours) supprimerCode(cle);
    return { ok: false, statut: 400, erreur: "کدی برای این شماره یافت نشد یا منقضی شده است؛ دوباره درخواست کنید." };
  }
  if (enCours.tentatives >= MAX_TENTATIVES) {
    supprimerCode(cle);
    return { ok: false, statut: 429, erreur: "تلاش‌های ناموفق بیش از حد مجاز است؛ کد جدید درخواست کنید." };
  }

  const calculee = Buffer.from(empreinteCode(but, telephone, code));
  const attendue = Buffer.from(enCours.empreinte);
  const bon = calculee.length === attendue.length && crypto.timingSafeEqual(calculee, attendue);

  if (!bon) {
    const tentatives = enCours.tentatives + 1;
    modifierJson<Record<string, CodeEnCours>>(FICHIER_CODES, {}, (actuel) => {
      if (actuel[cle] && actuel[cle].expireLe > maintenant) {
        return { ...actuel, [cle]: { ...actuel[cle], tentatives } };
      }
      return actuel;
    });
    if (tentatives >= MAX_TENTATIVES) supprimerCode(cle);
    return {
      ok: false,
      statut: 400,
      erreur: "کد واردشده صحیح نیست.",
      tentativesRestantes: Math.max(0, MAX_TENTATIVES - tentatives),
    };
  }

  // موفق: کد مصرف می‌شود (یک‌بارمصرف) و شماره ثبت می‌گردد.
  supprimerCode(cle);
  enregistrerTelephoneVerifie(telephone, but, nom);
  return { ok: true, telephone };
}

/* --------------------------------- شماره‌های تأییدشده --------------------------------- */

function enregistrerTelephoneVerifie(telephone: string, but: OtpBut, nom?: string): void {
  modifierJson<TelephoneVerifie[]>(FICHIER_TELEPHONES, [], (liste) => {
    const maintenant = new Date().toISOString();
    const i = liste.findIndex((t) => t.telephone === telephone);
    if (i >= 0) {
      const t = liste[i];
      t.derniereAcces = maintenant;
      t.verifications += 1;
      if (nom && !t.nom) t.nom = nom;
      if (!t.sources.includes(but)) t.sources.push(but);
      liste[i] = t;
    } else {
      liste.unshift({
        telephone,
        nom: nom || undefined,
        sources: [but],
        premierAcces: maintenant,
        derniereAcces: maintenant,
        verifications: 1,
      });
    }
    return liste;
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
export function lireTelephonesVerifies(): TelephoneVerifie[] {
  const l = lireJson<TelephoneVerifie[]>(FICHIER_TELEPHONES, []);
  return Array.isArray(l) ? l : [];
}

/**آمار کوتاه برای سربرگ صفحهٔ مدیریت. */
export function statistiquesTelephones(): { total: number; login: number; download: number } {
  const liste = lireTelephonesVerifies();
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
