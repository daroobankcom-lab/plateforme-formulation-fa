// lib/catalog.ts — کاتالوگ دوره‌ها، کتاب‌ها، مقالات و پرسش‌ها
import { ecrireJson, lireJson, slugifier } from "./store";
import type { CategorieLivreId, NiveauLivre } from "./librairie";
import { urlSlugLivre } from "./librairie";

// Taxonomie, projections et recommandations vivent dans `lib/librairie.ts`
// (module pur, importable côté client). On les ré-exporte ici pour que les
// imports historiques `@/lib/catalog` continuent de fonctionner.
export * from "./librairie";

export type Cours = {
  /** Stable internal identifier used by purchases, videos and progress storage. */
  slug: string;
  /** Public, English URL slug; keeping it separate preserves existing records. */
  urlSlug?: string;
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
  /** Stable internal identifier used by purchases, files and downloads. */
  slug: string;
  /** Public, English URL slug; keeping it separate preserves existing records. */
  urlSlug?: string;
  titre: string;
  /**
   * Titre rendu sur les pages de la plateforme (H1, `<title>`, OG, JSON-LD,
   * cartes). Certains ouvrages verrouillent le titre de l'édition officielle
   * (PDF et manifestes d'intégrité) : ce champ optionnel aligne l'affichage sans
   * toucher au titre officiel ni aux tests qui le protègent.
   */
  titreAffichage?: string;
  sousTitre: string;
  auteur: string;
  /**
   * نقش دوم روی صفحهٔ عنوان (« Series editor »، « Edited by »، « ترجمهٔ »، …) —
   * وقتی PDF خودش این نقش را می‌نویسد. خالی یعنی فقط `auteur`.
   */
  contributeur?: string;
  /** نام ناشر/مؤسسهٔ منتشرکننده، در صورت ذکر در کتاب. */
  editeur?: string;
  /** شابک (ISBN-13 یا ISBN-10) در صورت ذکرشدن در کتاب. */
  isbn?: string;
  /** سال انتشار واقعی نسخه (فقط با شواهد داخل کتاب). */
  annee?: number;
  resume: string;
  description: string;
  sommaire: string[];
  /** Prix en tomans. Absent = ouvrage sans prix affiché (ni 0, ni « gratuit »). */
  prix?: number;
  pages: number;
  format: string;
  couleur: string;
  fichier: string | null;
  couverture: string | null;
  publie: boolean;
  maj: string;
  /** Édition éditoriale, lorsqu'elle est renseignée dans le catalogue. */
  edition?: string;
  /* --- Enrichissements éditoriaux (facultatifs : les anciens JSON restent valides) --- */
  categorie?: CategorieLivreId;
  niveau?: NiveauLivre;
  /** Objectif pédagogique en une phrase. */
  objectif?: string;
  /** À qui l'ouvrage s'adresse (une à deux phrases). */
  publicCible?: string;
  /** Compétences acquises (3 à 5 puces courtes). */
  competences?: string[];
  /** Applications pratiques (2 à 3 puces courtes). */
  applications?: string[];
  /** Slugs de cours vidéo réellement présents dans courses.json. */
  coursAssocies?: string[];
  /**
   * Fiche au « دانلود و خرید کتاب … » : le préfixe commercial n'est ajouté qu'au
   * H1 et au `<title>` de la page dédiée. `titre`/`titreAffichage` restent la
   * source unique du panier, des commandes, des cartes et des métadonnées.
   */
  h1Achat?: boolean;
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
  /** Keep accessible for visitors, but exclude from search while content is duplicated. */
  noindex?: boolean;
};

export type Qa = { q: string; a: string };

/**
 * Version allégée d'un article : uniquement les champs nécessaires à
 * l'affichage d'une carte dans le catalogue.
 *
 * Pourquoi : `app/blog` est une page serveur qui transmet les articles à un
 * composant CLIENT. Sans cette projection, les 113 articles complets (blocs
 * de texte et images compris, 4,7 Mo) étaient sérialisés dans la réponse et
 * téléchargés par chaque visiteur, alors que le catalogue n'affiche que le
 * titre, l'extrait, la catégorie et la date.
 */
export type ArticleResume = Pick<
  Article,
  "slug" | "titre" | "extrait" | "categorie" | "date" | "auteur" | "image" | "tempsLecture" | "noindex"
>;

export function lireArticlesResumes(): ArticleResume[] {
  return lireTousArticles()
    .filter((a) => a.publie)
    .map((a) => ({
      slug: a.slug,
      titre: a.titre,
      extrait: a.extrait,
      categorie: a.categorie,
      date: a.date,
      auteur: a.auteur,
      image: a.image,
      tempsLecture: a.tempsLecture,
      noindex: a.noindex,
    }));
}

export function lireCours(): Cours[] {
  return lireJson<Cours[]>("courses.json", []).filter((c): c is Cours => Boolean(c && c.slug && c.publie));
}

export function urlSlugCours(cours: Pick<Cours, "slug" | "urlSlug">): string {
  return cours.urlSlug || cours.slug;
}


/** Résout le cours par son identifiant historique ou son slug public. */
export function lireCoursParSlug(slug: string): Cours | null {
  return (
    lireJson<Cours[]>("courses.json", []).find(
      (c) => (c.slug === slug || urlSlugCours(c) === slug) && c.publie,
    ) || null
  );
}

export function lireTousCours(): Cours[] {
  return lireJson<Cours[]>("courses.json", []).filter((c): c is Cours => Boolean(c && c.slug));
}

export function lireLivres(): Livre[] {
  // `filter` protège contre d'éventuelles entrées nulles dans le JSON.
  return lireJson<Livre[]>("books.json", []).filter((l): l is Livre => Boolean(l && l.slug));
}

export function lireLivresPublies(): Livre[] {
  return lireLivres()
    .filter((l) => l && l.publie)
    .sort((a, b) => a.titre.localeCompare(b.titre, "fa"));
}

/** Résout le livre par son identifiant historique ou son slug public. */
export function lireLivre(slug: string): Livre | null {
  return lireLivres().find((l) => l.slug === slug || urlSlugLivre(l) === slug) || null;
}

export function ecrireLivres(livres: Livre[]): void {
  // `require()` a été remplacé par un import direct : le module était chargé
  // hors du graphe de bundling de Turbopack, ce qui cassait le traçage des
  // fichiers pour la sortie « standalone » de Docker.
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
    .filter((a): a is Article => Boolean(a && a.slug))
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
