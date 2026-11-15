// lib/otp.ts — هستهٔ سیستم کد یک‌بارمصرف (OTP)
//
// وظایف این ماژول (بدون وابستگی خارجی) :
//  • نرمال‌سازی شمارهٔ موبایل ایران (۰۹…، +989…، 00989…، ارقام فارسی/عربی) ;
//  • تولید کد ۶ رقمی با مولد رمزنگاری‌امن (crypto.randomInt) ;
//  • ذخیرهٔ «اثر انگشتِ» کد با HMAC-SHA256 — کد خام هرگز روی دیسک نمی‌ماند ;
//  • اعتبار ۱۰ دقیقه (مطابق متن الگوی تأییدشدهٔ پنل)، فاصلهٔ ۹۰ ثانیه‌ای بین
//    دو ارسال، حداکثر ۵ تلاش برای هر کد ;
//  • ثبت شماره‌های تأییدشده در data/phones.json (نمایش در پنل مدیریت) و
//    همگام‌سازی اختیاری و غیرمسدودکننده با دفترچه تلفن ملی پیامک.
//
// مقصدهای (but) کد : "login" (ورود/ثبت‌نام) و "download" (دریافت منابع رایگان).
// کدِ مقصدِ «دانلود» هرگز برای «ورود» پذیرفته نمی‌شود (و برعکس).

import crypto from "node:crypto";
import { lireJson, modifierJson } from "./store";
import { envoyerOtpSms, ajouterContactRepertoire, modeSms, groupesConfigures } from "./sms";

/* --------------------------------- ثابت‌ها --------------------------------- */

export const DUREE_VALIDITE_S = 600; // ۱۰ دقیقه — مطابق متن الگوی پیامک
export const DELAI_RENVOI_S = 90; // فاصلهٔ حداقلی بین دو ارسال برای یک شماره
export const MAX_TENTATIVES = 5; // حداکثر تلاش برای وارد کردن هر کد

const FICHIER_CODES = "otp-codes.json";
const FICHIER_TELEPHONES = "phones.json";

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
  return crypto.randomInt(100000, 1000000).toString();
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
 * جریان: نرمال‌سازی → بررسی فاصلهٔ ارسال → تولید کد → ارسال پیامک →
 * ذخیرهٔ اثر انگشت با انقضای ۱۰ دقیقه. اگر ارسال پیامک شکست بخورد،
 * کدِ قبلی معتبر باقی می‌ماند (کاربر قفل نمی‌شود).
 */
export async function demanderCode(telephoneBrut: string, but: OtpBut): Promise<ResultatDemande> {
  const telephone = normaliserTelephone(telephoneBrut);
  if (!telephone) return { ok: false, statut: 400, erreur: "شمارهٔ موبایل معتبر نیست. نمونه: 09123456789" };

  const cle = `${but}:${telephone}`;
  const existant = lireCodes()[cle];
  const maintenant = Date.now();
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
  const envoi = await envoyerOtpSms(telephone, code);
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

  return { ok: true, expireEnS: DUREE_VALIDITE_S, renvoiApresS: DELAI_RENVOI_S };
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
  if (code.length !== 6) return { ok: false, statut: 400, erreur: "کد تأیید باید ۶ رقم باشد." };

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
