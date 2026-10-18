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
