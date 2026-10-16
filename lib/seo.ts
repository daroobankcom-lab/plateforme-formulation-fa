/**
 * Helpers SEO partagés.
 * `alternates(path)` ajoute la balise canonical relative à l'URL du site
 * (metadataBase du layout).
 */
export function alternates(path: string) {
  return { alternates: { canonical: path } } as const;
}

export const SITE_URL =
  process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
