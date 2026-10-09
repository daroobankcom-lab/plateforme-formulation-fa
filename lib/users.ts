// lib/users.ts — حساب‌های کاربری (data/users.json — هرگز روی گیت نمی‌رود)
import { ecrireJson, lireJson } from "./store";
import { hacherMotDePasse, verifierMotDePasse } from "./auth";

export type Compte = {
  id: string;
  name: string;
  email: string;
  password: string; // scrypt$sel$empreinte
  role: "student" | "admin";
  createdAt: string;
};

export function lireComptes(): Compte[] {
  const l = lireJson<Compte[]>("users.json", []);
  return Array.isArray(l) ? l : [];
}

export function trouverCompte(email: string): Compte | null {
  const cible = (email || "").trim().toLowerCase();
  return lireComptes().find((u) => u.email === cible) || null;
}

export function creerCompte(name: string, email: string, motDePasse: string): Compte {
  const cible = email.trim().toLowerCase();
  const compte: Compte = {
    id: "usr_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
    name: name.trim() || cible.split("@")[0],
    email: cible,
    password: hacherMotDePasse(motDePasse),
    role: "student",
    createdAt: new Date().toISOString(),
  };
  const tous = lireComptes();
  tous.push(compte);
  ecrireJson("users.json", tous);
  return compte;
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
