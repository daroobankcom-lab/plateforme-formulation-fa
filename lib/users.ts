// lib/users.ts — حساب‌های کاربری (PostgreSQL — جدول comptes ; هرگز روی گیت نمی‌رود)
//
// مهاجرت 2026-11 : data/users.json → جدول comptes. ساختار شیء «Compte»
// دست‌نخورده مانده (در ستون jsonb «doc») تا هیچ بخش دیگری از سیستم تغییر
// نکند؛ ستون‌های email/telephone برای جستجوهای ایندکس‌دار بالاتر آمده‌اند.
import crypto from "node:crypto";
import { query, avecTransaction } from "./db";
import { hacherMotDePasse, verifierMotDePasse } from "./auth";

/** شناسهٔ حساب : تصادفیِ رمزنگارانه (قابل حدس نیست — برخلاف Date.now). */
const nouvelIdCompte = () => "usr_" + crypto.randomBytes(9).toString("hex");

export type Compte = {
  id: string;
  name: string;
  email: string;
  password: string; // scrypt$sel$empreinte
  role: "student" | "admin";
  createdAt: string;
  /** شمارهٔ موبایل تأییدشده — فقط برای حساب‌های ساخته‌شده با ورود پیامکی. */
  telephone?: string;
  /** ایمیل تماس اختیاری (اعلان‌ها/گواهی‌ها) — جدا از کلید `email` سیستم. */
  emailContact?: string;
  /** کد ملی (۱۰ رقم، رقم کنترل معتبر) — بخشی از تکمیل پروفایل خرید. */
  codeMelli?: string;
};

type LigneDoc = { doc: Compte };

/** ردیف پرس‌وجو → شیء حساب (pg خودش jsonb را تجزیه می‌کند). */
function enCompte(ligne: { doc: unknown }): Compte | null {
  const c = ligne.doc;
  return c && typeof c === "object" && typeof (c as Compte).email === "string"
    ? (c as Compte)
    : null;
}

export async function lireComptes(): Promise<Compte[]> {
  const lignes = await query<{ doc: unknown }>(
    "SELECT doc FROM comptes ORDER BY doc->>'createdAt' ASC",
  );
  return lignes.map(enCompte).filter((c): c is Compte => c !== null);
}

export async function trouverCompte(email: string): Promise<Compte | null> {
  const cible = (email || "").trim().toLowerCase();
  if (!cible) return null;
  const lignes = await query<{ doc: unknown }>("SELECT doc FROM comptes WHERE email = $1", [cible]);
  return lignes.length ? enCompte(lignes[0]) : null;
}

/**
 * Crée un compte.
 *
 * Le rôle est TOUJOURS « student » : aucune valeur venant de l'appelant ne
 * peut élever les privilèges. L'unicité est garantie par la clé primaire
 * (email) — l'INSERT ... ON CONFLICT DO NOTHING remplace le cycle
 * « vérifier puis ajouter » d'autrefois : deux inscriptions simultanées ne
 * peuvent plus créer deux comptes pour le même e-mail.
 */
export async function creerCompte(name: string, email: string, motDePasse: string): Promise<Compte> {
  const cible = email.trim().toLowerCase();
  const compte: Compte = {
    id: nouvelIdCompte(),
    name: name.trim().slice(0, 120) || cible.split("@")[0],
    email: cible,
    password: hacherMotDePasse(motDePasse),
    role: "student",
    createdAt: new Date().toISOString(),
  };

  const lignes = await query<{ doc: unknown }>(
    "INSERT INTO comptes (email, telephone, doc) VALUES ($1, NULL, $2) " +
      "ON CONFLICT (email) DO NOTHING RETURNING doc",
    [cible, compte],
  );

  if (!lignes.length) throw new Error("Ce compte existe déjà.");
  return enCompte(lignes[0])!;
}

export async function verifierCompte(email: string, motDePasse: string): Promise<Compte | null> {
  const compte = await trouverCompte(email);
  if (!compte) return null;
  return verifierMotDePasse(motDePasse, compte.password) ? compte : null;
}

/** حذف اطلاعات محرمانه قبل از ارسال به مرورگر */
export function sansSecret(u: Compte | null) {
  if (!u) return null;
  const { password, ...propres } = u;
  return {
    ...propres,
    /** کانالِ ورودِ این حساب — برای UI پروفایل (فیلد قفل‌شده). */
    compteTelephone: estCompteTelephone(u),
    /** آیا پروفایل خرید کامل است (نام + کد ملی + کانال مقابل تأییدشده)؟ */
    profilComplet: profilComplet(u),
  };
}

/* --------------- تکمیل پروفایل خرید (۲۰۲۶-۱۲ — خواست مدیر) --------------- */

/** حسابِ ساخته‌شده با ورود پیامکی؟ (کلید داخلی {tel}@otp.local) */
export function estCompteTelephone(u: Pick<Compte, "email">): boolean {
  return u.email.trim().toLowerCase().endsWith("@otp.local");
}

const RE_EMAIL_CONTACT = /^[^\s@]{1,64}@[^\s@]{2,}\.[^\s@]{2,}$/;

/**
 * اعتبارسنجی کد ملی ایران : ۱۰ رقم + رقم کنترل استاندارد؛ ارقام فارسی/عربی
 * پذیرفته و به لاتین نرمال می‌شوند. رقمِ کنترل نادرست یا ارقام تماماً یکسان
 * رد می‌شوند. خروجی : کدِ نرمال‌شده یا null.
 */
export function validerCodeMelli(brut: string): string | null {
  const FA = "۰۱۲۳۴۵۶۷۸۹";
  const AR = "٠١٢٣٤٥٦٧٨٩";
  let s = "";
  for (const c of (brut || "").trim()) {
    const f = FA.indexOf(c);
    const a = AR.indexOf(c);
    s += f >= 0 ? String(f) : a >= 0 ? String(a) : c;
  }
  s = s.replace(/\D/g, "");
  if (!/^\d{10}$/.test(s)) return null;
  if (/^(\d)\1{9}$/.test(s)) return null; // 0000000000 و مشابه
  let somme = 0;
  for (let i = 0; i < 9; i++) somme += Number(s[i]) * (10 - i);
  const r = somme % 11;
  const attendu = r < 2 ? r : 11 - r;
  return Number(s[9]) === attendu ? s : null;
}

/** نام هنوز «واقعی» نشده؟ (خالی، یا همان پیش‌فرضِ بخش محلی ایمیل) */
function nomEstDefaut(u: Compte): boolean {
  const n = (u.name || "").trim();
  if (n.length < 3) return true;
  return n === u.email.split("@")[0];
}

/**
 * پروفایلِ خرید کامل : نام کامل + کد ملی + کانالِ مقابلِ ورود تأییدشده —
 * حساب پیامکی باید ایمیلِ تماسِ معتبر داشته باشد؛ حساب ایمیلی شمارهٔ موبایل.
 */
export function profilComplet(u: Compte): boolean {
  if (nomEstDefaut(u)) return false;
  if (!u.codeMelli || !/^\d{10}$/.test(u.codeMelli)) return false;
  if (estCompteTelephone(u)) {
    return RE_EMAIL_CONTACT.test((u.emailContact || "").trim().toLowerCase());
  }
  return /^09\d{9}$/.test(u.telephone || "");
}

/** ذخیرهٔ نام + کد ملی (کد ملی قبلاً با validerCodeMelli اعتبارسنجی شده). */
export async function miseAJourProfilCompte(
  email: string,
  nom: string,
  codeMelli?: string,
): Promise<Compte | null> {
  const nomPropre = nom.trim().slice(0, 120);
  if (nomPropre.length < 3) return null;
  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM comptes WHERE email = $1 FOR UPDATE", [email]);
    if (!r.rows.length) return null;
    const u = r.rows[0].doc as Compte;
    u.name = nomPropre;
    if (codeMelli) u.codeMelli = codeMelli;
    await client.query("UPDATE comptes SET doc = $2 WHERE email = $1", [email, u]);
    return u;
  });
}

/**
 * ثبت کانالِ مقابلِ تأییدشده (پس از OTP موفق) :
 * حساب پیامکی + ایمیل → emailContact ; حساب ایمیلی + پیامک → telephone
 * (ستون telephone هم به‌روز می‌شود تا جستجوهای شماره کار کنند).
 */
export async function enregistrerContactVerifie(
  email: string,
  contact: { canal: "sms" | "email"; valeur: string },
): Promise<Compte | null> {
  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM comptes WHERE email = $1 FOR UPDATE", [email]);
    if (!r.rows.length) return null;
    const u = r.rows[0].doc as Compte;
    if (contact.canal === "email") {
      u.emailContact = contact.valeur;
    } else {
      u.telephone = contact.valeur;
    }
    await client.query(
      contact.canal === "email"
        ? "UPDATE comptes SET doc = $2 WHERE email = $1"
        : "UPDATE comptes SET telephone = $2, doc = $3 WHERE email = $1",
      contact.canal === "email" ? [email, u] : [email, contact.valeur, u],
    );
    return u;
  });
}

/* --------------- ورود/ثبت‌نام با شمارهٔ موبایل (کد پیامکی OTP) --------------- */

/**
 * ایمیلِ داخلیِ پایدار برای حساب‌های پیامکی.
 *
 * کلید تمام سامانه (نشست، خریدها، سفارش‌ها) همان «email» است؛ برای کاربرانی
 * که با موبایل وارد می‌شوند یک ایمیل داخلی می‌سازیم تا هیچ بخش دیگری از
 * سیستم نیاز به تغییر نداشته باشد. این نشانی هرگز به کاربر نمایش داده
 * نمی‌شود — در رابط کاربری همیشه شمارهٔ موبایل نشان داده می‌شود.
 */
export function emailPourTelephone(telephone: string): string {
  return `${telephone}@otp.local`;
}

/** حسابِ متصل به یک شمارهٔ موبایل (ایمیل داخلی یا فیلد telephone). */
export async function trouverCompteParTelephone(telephone: string): Promise<Compte | null> {
  const email = emailPourTelephone(telephone);
  const lignes = await query<{ doc: unknown }>(
    "SELECT doc FROM comptes WHERE email = $1 OR telephone = $2 LIMIT 1",
    [email, telephone],
  );
  return lignes.length ? enCompte(lignes[0]) : null;
}

/**
 * ورود پیامکی: حساب را پیدا می‌کند یا — بار اول — می‌سازد.
 *
 * نام اختیاری است (شرط ثبت‌نام نیست) و بار بعدی هم قابل تکمیل است.
 * رمز عبوری تنظیم نمی‌شود: ورود به این حساب‌ها فقط با کد یک‌بارمصرف ممکن است
 * (verifierMotDePasse هش خالی را رد می‌کند). کل چرخه در یک تراکنش با
 * SELECT ... FOR UPDATE انجام می‌شود تا دو درخواست هم‌زمان روی هم نیفتند.
 */
export async function connecterOuCreerParTelephone(
  telephone: string,
  nom?: string,
  emailContact?: string,
): Promise<{ compte: Compte; nouveau: boolean }> {
  const email = emailPourTelephone(telephone);
  const nomPropre = (nom || "").trim().slice(0, 120);
  const emailPropre = (emailContact || "").trim().slice(0, 120);

  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM comptes WHERE email = $1 FOR UPDATE", [email]);
    if (r.rows.length) {
      const u = r.rows[0].doc as Compte;
      u.telephone = telephone;
      // نام فقط اگر قبلاً نداشته باشد پر می‌شود (تکمیل تدریجی پروفایل).
      if (nomPropre && !u.name) u.name = nomPropre;
      // ایمیل تماس اختیاری: هر بار که کاربر وارد کند به‌روز می‌شود.
      if (emailPropre) u.emailContact = emailPropre;
      await client.query("UPDATE comptes SET telephone = $2, doc = $3 WHERE email = $1", [
        email,
        telephone,
        u,
      ]);
      return { compte: u, nouveau: false };
    }

    const nouveauCompte: Compte = {
      id: nouvelIdCompte(),
      name: nomPropre,
      email,
      password: "", // بدون رمز — ورود فقط با کد پیامکی
      role: "student",
      createdAt: new Date().toISOString(),
      telephone,
      ...(emailPropre ? { emailContact: emailPropre } : {}),
    };
    await client.query(
      "INSERT INTO comptes (email, telephone, doc) VALUES ($1, $2, $3) " +
        "ON CONFLICT (email) DO UPDATE SET telephone = $2, doc = $3 RETURNING doc",
      [email, telephone, nouveauCompte],
    );
    return { compte: nouveauCompte, nouveau: true };
  });
}

/* --------------- ورود/ثبت‌نام با نشانی ایمیل (کد ایمیلی OTP) --------------- */

/**
 * ورود ایمیلی: حساب با همان نشانی واقعی پیدا یا — بار اول — ساخته می‌شود.
 *
 * کد یک‌بارمصرفِ رسیده به میل‌باکس، مالکیت نشانی را اثبات می‌کند — پس ورود
 * بدون رمز عبور معتبر است (همان قرارداد حساب‌های پیامکی). اگر حسابِ کلاسیک
 * (ثبت‌نام با رمز) با همین ایمیل وجود داشته باشد نیز همین‌طور وارد می‌شود.
 *
 * نام موقع ثبت‌نام پرسیده نمی‌شود (فرم یک‌مرحله‌ای): ابتدا نام نمایشی
 * پیش‌فرض = بخش محلیِ ایمیل (قبل از @)؛ کاربر بعداً از پروفایل خودش
 * (/account → POST /api/account) نام کامل را تکمیل می‌کند — لازمِ صدور
 * گواهینامهٔ دوره‌ها همان نامِ تکمیل‌شده است.
 * کل چرخه در یک تراکنش با SELECT ... FOR UPDATE — دو ورود هم‌زمان روی هم
 * نمی‌افتند و حساب تکراری ساخته نمی‌شود.
 */
export async function connecterOuCreerParEmail(
  email: string,
  nom?: string,
): Promise<{ compte: Compte; nouveau: boolean }> {
  const cible = email.trim().toLowerCase();
  const nomPropre = (nom || "").trim().slice(0, 120);
  // پیش‌فرضِ نمایشی: بخش محلی ایمیل (نام کامل بعداً از پروفایل).
  const nomDefaut = nomPropre || cible.split("@")[0].slice(0, 60) || "کاربر";

  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM comptes WHERE email = $1 FOR UPDATE", [cible]);
    if (r.rows.length) {
      const u = r.rows[0].doc as Compte;
      // نام فقط اگر هنوز پیش‌فرض/خالی است پر می‌شود (تکمیل تدریجی پروفایل).
      if (nomPropre && (!u.name || u.name === cible.split("@")[0])) u.name = nomPropre;
      await client.query("UPDATE comptes SET doc = $2 WHERE email = $1", [cible, u]);
      return { compte: u, nouveau: false };
    }

    const nouveauCompte: Compte = {
      id: nouvelIdCompte(),
      name: nomDefaut,
      email: cible,
      password: "", // بدون رمز — ورود فقط با کد ایمیلی
      role: "student",
      createdAt: new Date().toISOString(),
    };
    await client.query(
      "INSERT INTO comptes (email, doc) VALUES ($1, $2) " +
        "ON CONFLICT (email) DO UPDATE SET doc = $2 RETURNING doc",
      [cible, nouveauCompte],
    );
    return { compte: nouveauCompte, nouveau: true };
  });
}

/* --------------- تکمیل پروفایل (نام نمایشی) --------------- */

/**
 * ثبت/به‌روزرسانی نام کامل حساب — همان نامی که روی گواهینامهٔ دوره‌ها
 * درج می‌شود. تراکنش + FOR UPDATE؛ خالی/کوتاه رد می‌شود.
 */
export async function miseAJourNomCompte(email: string, nom: string): Promise<Compte | null> {
  const nomPropre = nom.trim().slice(0, 120);
  if (nomPropre.length < 3) return null;
  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM comptes WHERE email = $1 FOR UPDATE", [email]);
    if (!r.rows.length) return null;
    const u = r.rows[0].doc as Compte;
    u.name = nomPropre;
    await client.query("UPDATE comptes SET doc = $2 WHERE email = $1", [email, u]);
    return u;
  });
}
