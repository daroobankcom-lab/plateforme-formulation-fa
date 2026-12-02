import { readFileSync } from "node:fs";
import path from "node:path";
import type { NextConfig } from "next";

type RouteSlug = { slug: string; urlSlug?: string };

function lireSlugsRoute(fichier: string): RouteSlug[] {
  return JSON.parse(readFileSync(path.join(process.cwd(), "data", fichier), "utf8")) as RouteSlug[];
}

/** Nouvelle URL publique du catalogue des 31 formations vidéo. */
const BASE_COURS_VIDEO = "/video-cosmetic-formulation-courses";

const redirectionsCatalogue = [
  ...lireSlugsRoute("books.json").flatMap((book) => {
    const publicSlug = book.urlSlug || book.slug;
    if (publicSlug === book.slug) return [];
    return [
      { source: `/books/${book.slug}`, destination: `/books/${publicSlug}`, permanent: true },
      {
        source: `/books/confirmation/${book.slug}`,
        destination: `/books/confirmation/${publicSlug}`,
        permanent: true,
      },
    ];
  }),
  // Ancien slug interne → slug public anglais, sous les deux préfixes :
  // l'ancien (/courses, conservé pour les liens externes et les achats en
  // cours) et le nouveau (/video-cosmetic-formulation-courses).
  ...lireSlugsRoute("courses.json").flatMap((course) => {
    const publicSlug = course.urlSlug || course.slug;
    if (publicSlug === course.slug) return [];
    return [
      ...["/courses", BASE_COURS_VIDEO].flatMap((base) => [
        { source: `${base}/${course.slug}`, destination: `${BASE_COURS_VIDEO}/${publicSlug}`, permanent: true },
        {
          source: `${base}/${course.slug}/espace`,
          destination: `${BASE_COURS_VIDEO}/${publicSlug}/learn`,
          permanent: true,
        },
        {
          source: `${base}/${course.slug}/espace/:lecon`,
          destination: `${BASE_COURS_VIDEO}/${publicSlug}/learn/:lecon`,
          permanent: true,
        },
      ]),
    ];
  }),
];

const redirectionsStatiques = [
  {
    source: "/checkout/succes/:ref",
    destination: "/checkout/success/:ref",
    permanent: true,
  },
  { source: "/checkout/echec", destination: "/checkout/failure", permanent: true },
  {
    source: "/blog/sensory-evaluation-panel-Quantitative-Descriptive-Analysis-QDA-cosmetics",
    destination: "/blog/cosmetic-sensory-evaluation-panel-quantitative-descriptive-analysis",
    permanent: true,
  },
  // Ancienne adresse de la page des ateliers présentiels : la page a été
  // renommée avec une URL anglaise plus descriptive (SEO). Redirection
  // permanente (`permanent: true` → 308, équivalent SEO d'un 301) pour
  // conserver le référencement et les liens externes existants.
  {
    source: "/in-person",
    destination: "/in-person-cosmetic-formulation-workshops",
    permanent: true,
  },
  // Ancienne adresse de la page des formations en ligne : URL anglaise et
  // descriptive désormais, pour le référencement et la lisibilité. 308
  // (permanent) afin de conserver l'acquis SEO et d'éviter tout 404.
  {
    source: "/distance-learning",
    destination: "/online-cosmetic-formulation-courses",
    permanent: true,
  },
  // Ancienne adresse du catalogue des formations vidéo : le préfixe /courses
  // est trop générique pour le référencement et prêtait à confusion avec les
  // deux autres formats (présentiel, distanciel). Les règles par slug, plus
  // haut, restent prioritaires ; celles-ci couvrent le reste de l'arborescence
  // (leçons achetées, liens externes) sans casser un seul lien entrant. 308.
  {
    source: "/courses/:slug/espace",
    destination: `${BASE_COURS_VIDEO}/:slug/learn`,
    permanent: true,
  },
  {
    source: "/courses/:slug/espace/:lecon",
    destination: `${BASE_COURS_VIDEO}/:slug/learn/:lecon`,
    permanent: true,
  },
  { source: "/courses", destination: BASE_COURS_VIDEO, permanent: true },
  {
    source: "/courses/:slug/:suite*",
    destination: `${BASE_COURS_VIDEO}/:slug/:suite*`,
    permanent: true,
  },
  {
    source: "/courses/:slug",
    destination: `${BASE_COURS_VIDEO}/:slug`,
    permanent: true,
  },
];

/* --------------------------------------------------------------------------
 * En-têtes de sécurité (audit 2026-10)
 *
 * Le site n'exposait aucun en-tête de protection : pas de CSP, pas de
 * X-Frame-Options, pas de HSTS. Ils sont ajoutés ici, au niveau du serveur
 * Next, pour s'appliquer à toutes les réponses (pages et API).
 *
 * À propos de la CSP : Next.js (App Router) émet des scripts et des styles
 * en ligne, et le projet utilise beaucoup de styles inline. Une CSP stricte
 * sans 'unsafe-inline' casserait donc l'affichage. On adopte une CSP de
 * confinement (default-src 'self', object-src 'none', frame-ancestors
 * 'none', form-action 'self', base-uri 'self'), qui bloque déjà les
 * scénarios les plus courants (chargement de ressources externes,
 * mise en cadre du site, envoi de formulaire vers un autre domaine).
 * Le passage à une CSP avec nonce (via un middleware) reste recommandé :
 * voir le rapport d'audit.
 * -------------------------------------------------------------------------- */

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
const httpsActive = siteUrl.startsWith("https://");

const CSP = [
  "default-src 'self'",
  // 'unsafe-inline' est requis par les scripts de runtime de Next.js.
  "script-src 'self' 'unsafe-inline'" + (process.env.NODE_ENV !== "production" ? " 'unsafe-eval'" : ""),
  // Styles inline (composants React) + balises <style> des layouts.
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data: blob:",
  "font-src 'self' data:",
  "connect-src 'self'",
  // Iframes admises : lecteur vidéo (Bunny Stream / Videa, hôte re-validé à
  // l'enregistrement dans lib/videos.ts) et carte Google Maps de la page
  // « تماس با ما » (embed public, sans clé API — cf. lib/contact-info.ts).
  "frame-src 'self' https://iframe.mediadelivery.net https://player.bunny.net https://iframe.videa.hu https://*.bunnycdn.net https://*.mediadelivery.net https://www.google.com https://maps.google.com",
  "media-src 'self' blob: https://*.bunnycdn.net https://*.mediadelivery.net",
  "frame-ancestors 'none'",
  "form-action 'self'",
  "base-uri 'self'",
  "object-src 'none'",
].join("; ");

const entetesSecurite: Record<string, string> = {
  "Content-Security-Policy": CSP,
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "no-referrer",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=()",
  "X-Frame-Options": "SAMEORIGIN",
  "Cross-Origin-Opener-Policy": "same-origin",
};

// HSTS uniquement si le site est réellement servi en HTTPS : l'activer sur
// du http:// local rendrait le site inaccessible ensuite.
if (httpsActive) {
  entetesSecurite["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains";
}

const nextConfig: NextConfig = {
  // "standalone" uniquement pour le build Docker (DOCKER_BUILD=1 dans le Dockerfile) :
  // en local, `npm run start` fonctionne alors sans avertissement.
  output: process.env.DOCKER_BUILD === "1" ? "standalone" : undefined,
  images: { unoptimized: true },

  // درایور PostgreSQL نباید باندل شود — در زمان اجرا از node_modules بار
  // می‌شود (مهاجرت 2026-11 : lib/db.ts).
  serverExternalPackages: ["pg", "imapflow", "mailparser", "puppeteer"],

  // Ne pas annoncer la technologie utilisée.
  poweredByHeader: false,

  // Ne jamais renvoyer le corps complet d'une erreur en production.
  reactStrictMode: true,

  // Redirections permanentes vers les URL publiques en anglais.
  async redirects() {
    // Les règles par slug du catalogue passent avant les règles génériques :
    // un ancien slug interne saute directement vers l'URL publique définitive,
    // sans redirection intermédiaire.
    return [...redirectionsCatalogue, ...redirectionsStatiques];
  },

  async headers() {
    return [
      {
        source: "/:path*",
        headers: Object.entries(entetesSecurite).map(([key, value]) => ({ key, value })),
      },
    ];
  },
};

export default nextConfig;
