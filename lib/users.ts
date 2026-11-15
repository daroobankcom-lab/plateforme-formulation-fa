// lib/users.ts — حساب‌های کاربری (data/users.json — هرگز روی گیت نمی‌رود)
import { lireJson, modifierJson } from "./store";
import { hacherMotDePasse, verifierMotDePasse } from "./auth";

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
};

export function lireComptes(): Compte[] {
  const l = lireJson<Compte[]>("users.json", []);
  return Array.isArray(l) ? l : [];
}

export function trouverCompte(email: string): Compte | null {
  const cible = (email || "").trim().toLowerCase();
  return lireComptes().find((u) => u.email === cible) || null;
}

const FICHIER = "users.json";

/**
 * Crée un compte.
 *
 * Le rôle est TOUJOURS « student » : aucune valeur venant de l'appelant ne
 * peut élever les privilèges. La vérification « e-mail déjà pris » et
 * l'ajout sont faits dans la même opération atomique, sinon deux
 * inscriptions simultanées créaient deux comptes pour le même e-mail.
 */
export function creerCompte(name: string, email: string, motDePasse: string): Compte {
  const cible = email.trim().toLowerCase();
  let cree: Compte | null = null;

  modifierJson<Compte[]>(FICHIER, [], (tous) => {
    const existe = tous.some((u) => u.email === cible);
    if (existe) {
      // On ne crée rien ; l'appelant reçoit null doit gérer ce cas.
      return tous;
    }
    cree = {
      id: "usr_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
      name: name.trim().slice(0, 120) || cible.split("@")[0],
      email: cible,
      password: hacherMotDePasse(motDePasse),
      role: "student",
      createdAt: new Date().toISOString(),
    };
    return [...tous, cree];
  });

  if (!cree) throw new Error("Ce compte existe déjà.");
  return cree;
}

export function verifierCompte(email: string, motDePasse: string): Compte | null {
  const compte = trouverCompte(email);
  if (!compte) return null;
  return verifierMotDePasse(motDePasse, compte.password) ? compte : null;
}

/** حذف اطلاعات محرمانه قبل از ارسال به مرورگر */
export function sansSecret(u: Compte | null) {
  if (!u) return null;
  const { password, ...propres } = u;
  return propres;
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
export function trouverCompteParTelephone(telephone: string): Compte | null {
  const email = emailPourTelephone(telephone);
  return lireComptes().find((u) => u.telephone === telephone || u.email === email) || null;
}

/**
 * ورود پیامکی: حساب را پیدا می‌کند یا — بار اول — می‌سازد.
 *
 * نام اختیاری است (شرط ثبت‌نام نیست) و بار بعدی هم قابل تکمیل است.
 * رمز عبوری تنظیم نمی‌شود: ورود به این حساب‌ها فقط با کد یک‌بارمصرف ممکن است
 * (verifierMotDePasse هش خالی را رد می‌کند). ساخت حساب اتمی است تا دو
 * درخواست هم‌زمان دو حساب نسازند.
 */
export function connecterOuCreerParTelephone(
  telephone: string,
  nom?: string,
  emailContact?: string,
): { compte: Compte; nouveau: boolean } {
  const email = emailPourTelephone(telephone);
  const nomPropre = (nom || "").trim().slice(0, 120);
  const emailPropre = (emailContact || "").trim().slice(0, 120);
  let resultat: { compte: Compte; nouveau: boolean } | null = null;

  modifierJson<Compte[]>(FICHIER, [], (tous) => {
    const i = tous.findIndex((u) => u.email === email);
    if (i >= 0) {
      const u = tous[i];
      u.telephone = telephone;
      // نام فقط اگر قبلاً نداشته باشد پر می‌شود (تکمیل تدریجی پروفایل).
      if (nomPropre && !u.name) u.name = nomPropre;
      // ایمیل تماس اختیاری: هر بار که کاربر وارد کند به‌روز می‌شود.
      if (emailPropre) u.emailContact = emailPropre;
      tous[i] = u;
      resultat = { compte: u, nouveau: false };
      return tous;
    }
    const nouveauCompte: Compte = {
      id: "usr_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
      name: nomPropre,
      email,
      password: "", // بدون رمز — ورود فقط با کد پیامکی
      role: "student",
      createdAt: new Date().toISOString(),
      telephone,
      ...(emailPropre ? { emailContact: emailPropre } : {}),
    };
    resultat = { compte: nouveauCompte, nouveau: true };
    return [...tous, nouveauCompte];
  });

  if (!resultat) throw new Error("خطا در ایجاد حساب کاربری.");
  return resultat;
}
