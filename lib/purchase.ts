// lib/purchase.ts — ثبت خرید (حالت نمایشی : تأیید فوری، بدون پرداخت واقعی)
// قیمت همیشه سمت سرور از کاتالوگ خوانده می‌شود — هرگز از مرورگر.
import { lireJson, modifierJson } from "./store";
import { lireCoursParSlug, lireLivre, type Cours, type Livre } from "./catalog";
import { trouverFormation } from "./formations-en-ligne";
import type { TypeProduit } from "./cart";

export type Achat = {
  id: string;
  ref: string;
  email: string;
  type: TypeProduit;
  slug: string;
  titre: string;
  montant: number;
  statut: "paye" | "rembourse";
  createdAt: string;
};

export function lireAchats(): Achat[] {
  const l = lireJson<Achat[]>("purchases.json", []);
  return Array.isArray(l) ? l : [];
}

const FICHIER = "purchases.json";

export function achatsDe(email: string): Achat[] {
  const cible = (email || "").trim().toLowerCase();
  return lireAchats()
    .filter((a) => a.email === cible && a.statut === "paye")
    .sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
}

export function possede(email: string, type: TypeProduit, slug: string): boolean {
  return achatsDe(email).some((a) => a.type === type && a.slug === slug);
}

/** خرید را ثبت می‌کند؛ اگر قبلاً خریداری شده باشد همان رکورد قبلی برمی‌گردد. */
export function enregistrerAchat(email: string, type: TypeProduit, slug: string): Achat | null {
  const cible = email.trim().toLowerCase();

  // Prix et titre sont résolus AVANT l'écriture, depuis le catalogue :
  // jamais depuis ce que le navigateur envoie.
  let titre = "";
  let montant = 0;
  if (type === "book") {
    const livre = lireLivre(slug);
    if (!livre || !livre.publie) return null;
    titre = livre.titre;
    montant = livre.prix;
  } else if (type === "formation") {
    const formation = trouverFormation(slug);
    if (!formation) return null;
    titre = formation.titre;
    montant = formation.prix;
  } else {
    const cours = lireCoursParSlug(slug);
    if (!cours) return null;
    titre = cours.titre;
    montant = cours.prix;
  }

  let resultat: Achat | null = null;

  // Cycle « lire → vérifier → écrire » réalisé en une seule opération
  // atomique : un double clic ou deux requêtes simultanées ne créent plus
  // qu'un seul achat.
  modifierJson<Achat[]>(FICHIER, [], (liste) => {
    const deja = liste.find(
      (a) => a.email === cible && a.type === type && a.slug === slug && a.statut === "paye",
    );
    if (deja) {
      resultat = deja;
      return liste;
    }

    const achat: Achat = {
      id: "ach_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
      // Les achats utilisent le préfixe ACH- : ils ne peuvent plus être
      // confondus avec les références de commande ORD-.
      ref: "ACH-" + new Date().getFullYear() + "-" + Date.now().toString(36).toUpperCase(),
      email: cible,
      type,
      slug,
      titre,
      montant,
      statut: "paye",
      createdAt: new Date().toISOString(),
    };
    resultat = achat;
    return [...liste, achat];
  });

  return resultat;
}

export function statistiques() {
  const payes = lireAchats().filter((a) => a.statut === "paye");
  return {
    nombre: payes.length,
    ca: payes.reduce((s, a) => s + (a.montant || 0), 0),
    livres: payes.filter((a) => a.type === "book").length,
    cours: payes.filter((a) => a.type === "course").length,
    formations: payes.filter((a) => a.type === "formation").length,
  };
}

export function ventesParSlug(type: TypeProduit): Record<string, number> {
  const comptes: Record<string, number> = {};
  for (const a of lireAchats()) {
    if (a.statut !== "paye" || a.type !== type) continue;
    comptes[a.slug] = (comptes[a.slug] || 0) + 1;
  }
  return comptes;
}
