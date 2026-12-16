// lib/librairie.ts — taxonomie, projections et recommandations de la librairie.
//
// Module **pur** : aucune lecture de fichier. Il est importé à la fois par les
// pages serveur (`app/books/…`) et par le catalogue client
// (`components/BooksCatalog.tsx`). Garder `node:fs` hors de ce module évite
// d'embarquer le système de fichiers dans le bundle navigateur.
import type { Cours, Livre } from "./catalog";

/** Catégories éditoriales de la librairie — une seule par livre. */
export type CategorieLivreId =
  | "fondamentaux"
  | "matieres"
  | "peau"
  | "cheveux"
  | "hygiene"
  | "maquillage"
  | "qualite"
  | "marche";

export type NiveauLivre = "مبتدی" | "متوسط" | "پیشرفته" | "همه سطوح";

export type CategorieLivre = {
  id: CategorieLivreId;
  /** Titre affiché (persan). */
  titre: string;
  /** Phrase de cadrage affichée sous le titre de la catégorie. */
  resume: string;
  /** Icône du composant Icon. */
  icone: "flask" | "droplets" | "droplet" | "infinity" | "award" | "zap" | "book";
  /** Thème de l'atelier présentiel associé (page /in-person-…). */
  atelier: string;
  /** Métiers / services où les livres de la catégorie sont utiles. */
  domaines: string[];
};

/**
 * Taxonomie de la librairie.
 *
 * Elle remplace le « mur » de 55 cartes par huit entrées lisibles. L'ordre est
 * éditorial : des fondements vers les applications, puis la qualité et le
 * marché. Les identifiants sont stockés dans `books.json` (`categorie`).
 */
export const CATEGORIES_LIVRES: CategorieLivre[] = [
  {
    id: "fondamentaux",
    titre: "مبانی و فرمولاسیون",
    resume: "امولسیون، فازها، رئولوژی و روش ساخت؛ ستون فقرات هر فرمول.",
    icone: "flask",
    atelier: "فرمولاسیون کرم و امولسیون",
    domaines: ["تحقیق و توسعهٔ محصول", "فرمولاسیون آزمایشگاهی", "تولید پایلوت"],
  },
  {
    id: "matieres",
    titre: "مواد اولیه و مواد مؤثره",
    resume: "شناخت INCI، روغن‌ها، عصاره‌ها و فعال‌های پرکاربرد با شواهد.",
    icone: "droplets",
    atelier: "توسعه و بهینه‌سازی فرمولاسیون",
    domaines: ["ارزیابی و خرید مواد اولیه", "تحقیق و توسعهٔ محصول", "تأمین و کنترل کیفیت"],
  },
  {
    id: "peau",
    titre: "مراقبت از پوست",
    resume: "از پوست چرب و حساس تا ضدآفتاب، لک و پیری پوست.",
    icone: "droplet",
    atelier: "فرمولاسیون سرم و محصولات مراقبت صورت",
    domaines: ["فرمولاسیون مراقبت پوست", "مشاورهٔ پوست و محصول", "آموزش و محتوای تخصصی"],
  },
  {
    id: "cheveux",
    titre: "مو و پوست سر",
    resume: "ساختار ساقه، آسیب، ریزش و محصولات مراقبت و ترمیم مو.",
    icone: "infinity",
    atelier: "فرمولاسیون نرم‌کننده و ماسک مو",
    domaines: ["فرمولاسیون محصولات مو", "آموزش سالن و متخصصان", "تحقیق و توسعه"],
  },
  {
    id: "hygiene",
    titre: "شوینده، صابون و بهداشت",
    resume: "سورفکتانت‌ها، شامپو، صابون و محصولات بهداشتی روزمره.",
    icone: "droplets",
    atelier: "فرمولاسیون محصولات بهداشتی بدن",
    domaines: ["فرمولاسیون شوینده و صابون", "تولید کوچک‌مقیاس", "کنترل کیفیت"],
  },
  {
    id: "maquillage",
    titre: "آرایش و محصولات رنگی",
    resume: "پیگمنت، پوشش، ماندگاری و معماری فرمول‌های رنگی.",
    icone: "award",
    atelier: "فرمولاسیون محصولات آرایشی رنگی (میکاپ)",
    domaines: ["فرمولاسیون محصولات رنگی", "توسعهٔ سبد میکاپ", "ارزیابی ماندگاری"],
  },
  {
    id: "qualite",
    titre: "پایداری، ایمنی و کنترل کیفیت",
    resume: "نگه‌دارنده، آزمون پایداری، ارزیابی حسی و ایمنی محصول.",
    icone: "zap",
    atelier: "نگهداری و پایداری محصولات آرایشی و بهداشتی",
    domaines: ["کنترل کیفیت و پایداری", "ایمنی و ارزیابی محصول", "مستندسازی و GMP"],
  },
  {
    id: "marche",
    titre: "بازار، برند و مقررات",
    resume: "ثبت محصول، پرونده ایمنی، برندسازی و فروش آنلاین.",
    icone: "book",
    atelier: "کنترل کیفیت و ارزیابی محصولات آرایشی و بهداشتی",
    domaines: ["ثبت و امور مقرراتی", "برندسازی و فروش", "صادرات و توسعهٔ بازار"],
  },
];

export function urlSlugLivre(livre: Pick<Livre, "slug" | "urlSlug">): string {
  return livre.urlSlug || livre.slug;
}

/**
 * Titre à afficher pour un ouvrage.
 *
 * `titre` reste le titre de l'édition officielle (celui que le PDF et les
 * manifestes d'intégrité verrouillent). `titreAffichage`, quand il est renseigné,
 * est le titre de la page dédiée : c'est lui qui alimente H1, `<title>`, Open
 * Graph, Twitter, JSON-LD et les cartes du catalogue.
 */
export function titreAffichage(livre: Pick<Livre, "titre" | "titreAffichage">): string {
  return livre.titreAffichage?.trim() || livre.titre;
}

/* -------------------------------------------------------------------------- */
/* Librairie : taxonomie, projections et recommandations                       */
/* -------------------------------------------------------------------------- */

/**
 * Projection légère d'un livre pour le catalogue client (cartes).
 *
 * `titre` y est le **titre affiché** (`titreAffichage` quand il existe) : le
 * catalogue client n'a pas à connaître le titre officiel verrouillé de
 * l'édition, et c'est ce titre qui est montré sur les cartes.
 */
export type LivreCarte = Pick<
  Livre,
  | "slug"
  | "urlSlug"
  | "titre"
  | "sousTitre"
  | "resume"
  | "prix"
  | "pages"
  | "format"
  | "couleur"
  | "couverture"
  | "categorie"
  | "niveau"
>;

export function carteLivre(livre: Livre): LivreCarte {
  return {
    slug: livre.slug,
    urlSlug: livre.urlSlug,
    titre: titreAffichage(livre),
    sousTitre: livre.sousTitre,
    resume: livre.resume,
    prix: livre.prix,
    pages: livre.pages,
    format: livre.format,
    couleur: livre.couleur,
    couverture: livre.couverture,
    categorie: livre.categorie,
    niveau: livre.niveau,
  };
}

/** Catégorie éditoriale d'un livre (repli : « مبانی و فرمولاسیون »). */
export function categorieDeLivre(livre: Pick<Livre, "categorie">): CategorieLivre {
  return CATEGORIES_LIVRES.find((c) => c.id === livre.categorie) ?? CATEGORIES_LIVRES[0];
}

export function niveauDeLivre(livre: Pick<Livre, "niveau">): NiveauLivre {
  return livre.niveau ?? "همه سطوح";
}

/** Livres de la même catégorie, à défaut les titres voisins du catalogue. */
export function livresAssocies(livre: Livre, tous: Livre[], limite = 4): Livre[] {
  const memeCategorie = tous.filter(
    (l) => l.slug !== livre.slug && l.categorie && l.categorie === livre.categorie,
  );
  if (memeCategorie.length >= limite) return memeCategorie.slice(0, limite);
  const autres = tous.filter(
    (l) => l.slug !== livre.slug && !memeCategorie.some((m) => m.slug === l.slug),
  );
  return [...memeCategorie, ...autres].slice(0, limite);
}

/**
 * Cours vidéo associés à un livre : uniquement des slugs réellement présents
 * dans `courses.json` et publiés, dans l'ordre éditorial défini par le livre.
 */
export function coursDuLivre(livre: Pick<Livre, "coursAssocies">, cours: Cours[], limite = 3): Cours[] {
  const parSlug = new Map(cours.map((c) => [c.slug, c]));
  return (livre.coursAssocies ?? [])
    .map((slug) => parSlug.get(slug))
    .filter((c): c is Cours => Boolean(c))
    .slice(0, limite);
}

/**
 * Livres qui recommandent ce cours (maillage inverse livre → cours → livre).
 * Sert la section « کتاب‌های مرتبط » de la fiche cours.
 */
export function livresDuCours(
  cours: Pick<Cours, "slug">,
  livres: Livre[],
  limite = 3,
): Livre[] {
  return livres
    .filter((l) => l.publie && (l.coursAssocies ?? []).includes(cours.slug))
    .slice(0, limite);
}
