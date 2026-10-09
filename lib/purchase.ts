// lib/purchase.ts — ثبت خرید (حالت نمایشی : تأیید فوری، بدون پرداخت واقعی)
// قیمت همیشه سمت سرور از کاتالوگ خوانده می‌شود — هرگز از مرورگر.
import { ecrireJson, lireJson } from "./store";
import { lireCoursParSlug, lireLivre, type Cours, type Livre } from "./catalog";

export type Achat = {
  id: string;
  ref: string;
  email: string;
  type: "book" | "course";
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

function ecrireAchats(liste: Achat[]): void {
  ecrireJson("purchases.json", liste);
}

export function achatsDe(email: string): Achat[] {
  const cible = (email || "").trim().toLowerCase();
  return lireAchats()
    .filter((a) => a.email === cible && a.statut === "paye")
    .sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
}

export function possede(email: string, type: "book" | "course", slug: string): boolean {
  return achatsDe(email).some((a) => a.type === type && a.slug === slug);
}

/** خرید را ثبت می‌کند؛ اگر قبلاً خریداری شده باشد همان رکورد قبلی برمی‌گردد. */
export function enregistrerAchat(email: string, type: "book" | "course", slug: string): Achat | null {
  const cible = email.trim().toLowerCase();
  const existant = achatsDe(cible).find((a) => a.type === type && a.slug === slug);
  if (existant) return existant;

  let article: Livre | Cours | null = null;
  let titre = "";
  let montant = 0;
  if (type === "book") {
    const livre = lireLivre(slug);
    if (!livre || !livre.publie) return null;
    article = livre;
    titre = livre.titre;
    montant = livre.prix;
  } else {
    const cours = lireCoursParSlug(slug);
    if (!cours) return null;
    article = cours;
    titre = cours.titre;
    montant = cours.prix;
  }

  const liste = lireAchats();
  const ref = "ORD-" + new Date().getFullYear() + "-" + String(liste.length + 1).padStart(4, "0");
  const achat: Achat = {
    id: "ach_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
    ref,
    email: cible,
    type,
    slug,
    titre,
    montant,
    statut: "paye",
    createdAt: new Date().toISOString(),
  };
  liste.push(achat);
  ecrireAchats(liste);
  return achat;
}

export function statistiques() {
  const payes = lireAchats().filter((a) => a.statut === "paye");
  return {
    nombre: payes.length,
    ca: payes.reduce((s, a) => s + (a.montant || 0), 0),
    livres: payes.filter((a) => a.type === "book").length,
    cours: payes.filter((a) => a.type === "course").length,
  };
}

export function ventesParSlug(type: "book" | "course"): Record<string, number> {
  const comptes: Record<string, number> = {};
  for (const a of lireAchats()) {
    if (a.statut !== "paye" || a.type !== type) continue;
    comptes[a.slug] = (comptes[a.slug] || 0) + 1;
  }
  return comptes;
}
