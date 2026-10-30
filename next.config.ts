import { readFileSync } from "node:fs";
import path from "node:path";
import type { NextConfig } from "next";

type RouteSlug = { slug: string; urlSlug?: string };

function lireSlugsRoute(fichier: string): RouteSlug[] {
  return JSON.parse(readFileSync(path.join(process.cwd(), "data", fichier), "utf8")) as RouteSlug[];
}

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
  ...lireSlugsRoute("courses.json").flatMap((course) => {
    const publicSlug = course.urlSlug || course.slug;
    if (publicSlug === course.slug) return [];
    return [
      { source: `/courses/${course.slug}`, destination: `/courses/${publicSlug}`, permanent: true },
      {
        source: `/courses/${course.slug}/espace`,
        destination: `/courses/${publicSlug}/learn`,
        permanent: true,
      },
      {
        source: `/courses/${course.slug}/espace/:lecon`,
        destination: `/courses/${publicSlug}/learn/:lecon`,
        permanent: true,
      },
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
  // Lecteur vidéo : seules les intégrations Bunny Stream/Videa sont admises en
  // iframe ; l'hôte est re-validé à l'enregistrement (lib/videos.ts).
  "frame-src 'self' https://iframe.mediadelivery.net https://player.bunny.net https://iframe.videa.hu https://*.bunnycdn.net https://*.mediadelivery.net",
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

  // Ne pas annoncer la technologie utilisée.
  poweredByHeader: false,

  // Ne jamais renvoyer le corps complet d'une erreur en production.
  reactStrictMode: true,

  // Redirections permanentes vers les URL publiques en anglais.
  async redirects() {
    return [...redirectionsStatiques, ...redirectionsCatalogue];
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
