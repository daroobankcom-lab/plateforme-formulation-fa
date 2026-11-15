import type { MetadataRoute } from "next";
import { lireCours, lireLivresPublies, lireArticlesResumes, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
import { BASE_FORMATIONS_EN_LIGNE, FORMATIONS_EN_LIGNE } from "@/lib/formations-en-ligne";

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

/**
 * Sitemap dynamique : routes publiques + contenu du catalogue
 * (dورة‌ها، کتاب‌ها، مقالات). À régénérer au build : Next le fait
 * automatiquement en mode production.
 */
export default function sitemap(): MetadataRoute.Sitemap {
  const auj = new Date();

  const statiques: MetadataRoute.Sitemap = [
    { url: `${SITE_URL}/`, lastModified: auj, changeFrequency: "weekly", priority: 1 },
    { url: `${SITE_URL}/video-cosmetic-formulation-courses`, lastModified: auj, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE_URL}/books`, lastModified: auj, changeFrequency: "weekly", priority: 0.9 },
    { url: `${SITE_URL}/blog`, lastModified: auj, changeFrequency: "weekly", priority: 0.8 },
    { url: `${SITE_URL}/about`, lastModified: auj, changeFrequency: "monthly", priority: 0.6 },
    { url: `${SITE_URL}/contact`, lastModified: auj, changeFrequency: "monthly", priority: 0.5 },
    { url: `${SITE_URL}/faq`, lastModified: auj, changeFrequency: "monthly", priority: 0.6 },
    { url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}`, lastModified: auj, changeFrequency: "monthly", priority: 0.9 },
    { url: `${SITE_URL}/in-person-cosmetic-formulation-workshops`, lastModified: auj, changeFrequency: "monthly", priority: 0.8 },
    { url: `${SITE_URL}/free-cosmetic-formulations`, lastModified: auj, changeFrequency: "weekly", priority: 0.7 },
    { url: `${SITE_URL}/privacy`, lastModified: auj, changeFrequency: "yearly", priority: 0.2 },
    { url: `${SITE_URL}/terms`, lastModified: auj, changeFrequency: "yearly", priority: 0.2 },
  ];

  const cours: MetadataRoute.Sitemap = lireCours().map((c) => ({
    url: `${SITE_URL}/video-cosmetic-formulation-courses/${urlSlugCours(c)}`,
    lastModified: auj,
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  const livres: MetadataRoute.Sitemap = lireLivresPublies().map((l) => ({
    url: `${SITE_URL}/books/${urlSlugLivre(l)}`,
    lastModified: auj,
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  const articles: MetadataRoute.Sitemap = lireArticlesResumes()
    .filter((a) => !a.noindex)
    .map((a) => ({
      url: `${SITE_URL}/blog/${a.slug}`,
      lastModified: a.date ? new Date(a.date) : auj,
      changeFrequency: "yearly" as const,
      priority: 0.6,
    }));

  // Vingt pages de formation en ligne : contenu éditorial stable, priorité
  // haute car ce sont les pages d'entrée de la section.
  const formations: MetadataRoute.Sitemap = FORMATIONS_EN_LIGNE.map((f) => ({
    url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${f.slug}`,
    lastModified: auj,
    changeFrequency: "monthly" as const,
    priority: 0.8,
  }));

  return [...statiques, ...cours, ...livres, ...articles, ...formations];
}
