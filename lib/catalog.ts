// lib/catalog.ts — کاتالوگ دوره‌ها، کتاب‌ها، مقالات و پرسش‌ها
import { lireJson, slugifier } from "./store";

export type Cours = {
  slug: string;
  titre: string;
  sousTitre: string;
  pole: string;
  niveau: "مبتدی" | "متوسط" | "پیشرفته" | "همه سطوح";
  dureeHeures: number;
  seances: number;
  prix: number; // تومان
  resume: string;
  description: string;
  programme: string[]; // سرفصل‌ها
  matieres: string[]; // مواد اولیه شاخص
  couleur: string;
  image: string | null;
  publie: boolean;
};

export type Livre = {
  slug: string;
  titre: string;
  sousTitre: string;
  auteur: string;
  resume: string;
  description: string;
  sommaire: string[];
  prix: number; // تومان
  pages: number;
  format: string;
  couleur: string;
  fichier: string | null;
  couverture: string | null;
  publie: boolean;
  maj: string;
};

export type BlocArticle =
  | { t: "h2" | "h3" | "p"; c: string }
  | { t: "ul"; items: string[] }
  | { t: "quote"; c: string }
  | { t: "img"; src: string; alt: string; legende?: string };

export type Article = {
  slug: string;
  titre: string;
  categorie: string;
  date: string;
  auteur: string;
  extrait: string;
  image: string | null;
  coursLie?: string;
  tempsLecture?: number;
  blocs: BlocArticle[];
  publie: boolean;
};

export type Qa = { q: string; a: string };

export function lireCours(): Cours[] {
  return lireJson<Cours[]>("courses.json", []).filter((c) => c && c.publie);
}

export function lireCoursParSlug(slug: string): Cours | null {
  return lireJson<Cours[]>("courses.json", []).find((c) => c.slug === slug && c.publie) || null;
}

export function lireTousCours(): Cours[] {
  return lireJson<Cours[]>("courses.json", []);
}

export function lireLivres(): Livre[] {
  return lireJson<Livre[]>("books.json", []);
}

export function lireLivresPublies(): Livre[] {
  return lireLivres()
    .filter((l) => l && l.publie)
    .sort((a, b) => a.titre.localeCompare(b.titre, "fa"));
}

export function lireLivre(slug: string): Livre | null {
  return lireLivres().find((l) => l.slug === slug) || null;
}

export function ecrireLivres(livres: Livre[]): void {
  const { ecrireJson } = require("./store") as typeof import("./store");
  ecrireJson("books.json", livres);
}

export function slugLibreLivre(titre: string): string {
  const base = slugifier(titre) || "book";
  const existants = new Set(lireLivres().map((l) => l.slug));
  if (!existants.has(base)) return base;
  let n = 2;
  while (existants.has(base + "-" + n)) n += 1;
  return base + "-" + n;
}

export function lireTousArticles(): Article[] {
  return lireJson<Article[]>("articles.json", [])
    .filter((a) => a && a.slug)
    .sort((a, b) => (a.date < b.date ? 1 : -1));
}

export function lireArticles(): Article[] {
  return lireTousArticles().filter((a) => a.publie);
}

export function lireArticle(slug: string, inclureBrouillon = false): Article | null {
  return (inclureBrouillon ? lireTousArticles() : lireArticles()).find((a) => a.slug === slug) || null;
}

export function lireFaq(): Qa[] {
  return lireJson<Qa[]>("faq.json", []);
}
