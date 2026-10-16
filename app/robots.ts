import type { MetadataRoute } from "next";

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

/**
 * Robots.txt dynamique — le domaine provient de NEXT_PUBLIC_SITE_URL.
 * Les pages de compte et d'administration ne sont pas indexables.
 */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: "*",
        allow: "/",
        disallow: ["/admin", "/account", "/api/", "/books/confirmation/"],
      },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
