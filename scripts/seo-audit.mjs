#!/usr/bin/env node
/**
 * Audit SEO sans navigateur — Plateforme Formulation (version persane)
 * ---------------------------------------------------------------------
 * Parcours toutes les routes publiques, vérifie les balises essentielles
 * (title, meta description, canonical, Open Graph, h1, alt images,
 * JSON-LD), détecte les liens internes morts (404), et contrôle les
 * fichiers de site (robots.txt, sitemap.xml, favicon).
 *
 * Usage :
 *   npm run build
 *   npm start -- -p 3000   (dans un autre terminal)
 *   npm run seo:audit                      (controle http://127.0.0.1:3000)
 *   npm run seo:audit -- --url http://X    (autre origine)
 */

import { readFileSync } from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const urlFlag = args.indexOf("--url");
const BASE = urlFlag !== -1 ? args[urlFlag + 1].replace(/\/$/, "") : "http://127.0.0.1:3000";

const ROOT = process.cwd();
const lireJson = (f) => {
  try {
    return JSON.parse(readFileSync(path.join(ROOT, "data", f), "utf8"));
  } catch {
    return [];
  }
};

const cours = lireJson("courses.json");

/**
 * Slugs des vingt formations en ligne. Le contenu éditorial vit dans
 * `lib/formations-en-ligne/data-*.ts` (source unique de vérité côté app) :
 * l'audit lit les slugs directement à la source pour ne jamais diverger.
 */
const slugsFormationsEnLigne = ["data-1", "data-2", "data-3", "data-4"]
  .flatMap((fichier) => {
    const chemin = path.join(process.cwd(), "lib", "formations-en-ligne", `${fichier}.ts`);
    const source = readFileSync(chemin, "utf8");
    return [...source.matchAll(/slug:\s*"([^"]+)"/g)].map((m) => m[1]);
  });
const livres = lireJson("books.json");
const articles = lireJson("articles.json");

/* ------------------------------------------------------------------ */
/* Construction de la liste des routes à auditer                        */
/* ------------------------------------------------------------------ */

const routes = [
  "/",
  "/about",
  "/video-cosmetic-formulation-courses",
  "/books",
  "/blog",
  "/contact",
  "/faq",
  "/online-cosmetic-formulation-courses",
  ...slugsFormationsEnLigne.map((slug) => `/online-cosmetic-formulation-courses/${slug}`),
  "/in-person-cosmetic-formulation-workshops",
  "/privacy",
  "/terms",
  "/login",
  ...cours.map((c) => `/video-cosmetic-formulation-courses/${c.urlSlug || c.slug}`),
  ...livres.map((l) => `/books/${l.urlSlug || l.slug}`),
  ...articles.map((a) => `/blog/${a.slug}`),
];

const routesLegacy = [
  ...cours.filter((c) => c.slug !== (c.urlSlug || c.slug)).map((c) => `/video-cosmetic-formulation-courses/${c.slug}`),
  ...livres.filter((l) => l.slug !== (l.urlSlug || l.slug)).map((l) => `/books/${l.slug}`),
  "/blog/sensory-evaluation-panel-Quantitative-Descriptive-Analysis-QDA-cosmetics",
  // Anciennes adresses des pages « ateliers présentiels » et « formations en
  // ligne » (redirections 308 vers les nouvelles URL anglaises).
  "/in-person",
  "/distance-learning",
  // Inscription et connexion sont fusionnées : /register renvoie
  // définitivement (308) vers la page unifiée /login.
  "/register",
];

const resultats = [];
const liensInternesMorts = new Map(); // href -> [pages ou presentes]

const attr = (html, re) => {
  const m = html.match(re);
  return m ? m[1] : null;
};

function auditerHtml(chemin, html, statut) {
  const p = {
    chemin,
    statut,
    titre: attr(html, /<title[^>]*>([\s\S]*?)<\/title>/i)?.trim() ?? null,
    description: attr(html, /<meta[^>]+name=["']description["'][^>]+content=["']([\s\S]*?)["']/i) ??
      attr(html, /<meta[^>]+content=["']([\s\S]*?)["'][^>]+name=["']description["']/i) ?? null,
    canonical: attr(html, /<link[^>]+rel=["']canonical["'][^>]+href=["']([\s\S]*?)["']/i),
    ogTitre: attr(html, /<meta[^>]+property=["']og:title["'][^>]+content=["']([\s\S]*?)["']/i),
    ogDescription: attr(html, /<meta[^>]+property=["']og:description["'][^>]+content=["']([\s\S]*?)["']/i),
    ogImage: attr(html, /<meta[^>]+property=["']og:image["'][^>]+content=["']([\s\S]*?)["']/i),
    ogLocale: attr(html, /<meta[^>]+property=["']og:locale["'][^>]+content=["']([\s\S]*?)["']/i),
    lang: attr(html, /<html[^>]+lang=["']([\w-]+)["']/i),
    dir: attr(html, /<html[^>]+dir=["']([\w]+)["']/i),
    h1: (html.match(/<h1[\s>]/gi) || []).length,
    imagesSansAlt: 0,
    imagesTotal: (html.match(/<img[\s>]/gi) || []).length,
    jsonLd: (html.match(/<script[^>]+application\/ld\+json/gi) || []).length,
    noindex: /<meta[^>]+name=["']robots["'][^>]+content=["'][^"']*noindex/.test(html),
    liensInternes: [],
    problemes: [],
  };

  // images sans alt (alt="" = image décorative, accepté si volontaire)
  const imgTags = html.match(/<img\b[^>]*>/gi) || [];
  for (const tag of imgTags) {
    const a = tag.match(/alt=["']([^"']*)["']/i);
    if (!a) p.imagesSansAlt++; // pas d'attribut alt du tout
  }

  // liens internes
  const aTags = html.match(/<a\b[^>]*>/gi) || [];
  for (const tag of aTags) {
    const href = tag.match(/href=["']([^"']*)["']/i);
    if (!href) continue;
    const h = href[1];
    if (h.startsWith("/") && !h.startsWith("//") && !h.startsWith("/api/")) {
      p.liensInternes.push(h);
    }
  }

  // ---- contrôles ----
  const pb = p.problemes;
  if (p.titre == null) pb.push("pas de <title>");
  else {
    // le persan est compact : seuil adapté (15 caractères minimum)
    if (p.titre.length < 15) pb.push(`titre trop court (${p.titre.length} caractères)`);
    if (p.titre.length > 70) pb.push(`titre trop long (${p.titre.length} caractères)`);
  }
  if (!p.description) pb.push("pas de meta description");
  else if (p.description.length < 60) pb.push(`meta description trop courte (${p.description.length})`);
  else if (p.description.length > 170) pb.push(`meta description trop longue (${p.description.length})`);
  // les pages noindex (login, register, compte, admin) n'ont PAS de
  // canonical par design — contrôle ignoré pour elles
  if (!p.noindex && !p.canonical) pb.push("pas de balise canonical");
  if (!p.noindex && p.canonical) {
    try {
      const canonique = new URL(p.canonical, BASE).pathname;
      if (canonique !== chemin) pb.push(`canonical pointe vers ${canonique} au lieu de ${chemin}`);
    } catch {
      pb.push("balise canonical invalide");
    }
  }
  if (!p.ogTitre) pb.push("pas d'og:title");
  if (!p.ogDescription) pb.push("pas d'og:description");
  if (!p.ogImage) pb.push("pas d'og:image");
  if (p.ogLocale !== "fa_IR") pb.push(`og:locale attendu fa_IR (trouvé : ${p.ogLocale ?? "absent"})`);
  if (p.lang !== "fa") pb.push(`html lang attendu "fa" (trouvé : ${p.lang ?? "absent"})`);
  if (p.dir !== "rtl") pb.push(`html dir attendu "rtl" (trouvé : ${p.dir ?? "absent"})`);
  if (p.h1 === 0) pb.push("pas de <h1>");
  if (p.h1 > 1) pb.push(`plusieurs <h1> (${p.h1})`);
  if (p.imagesSansAlt > 0) pb.push(`${p.imagesSansAlt}/${p.imagesTotal} image(s) sans alt`);

  return p;
}

/* ------------------------------------------------------------------ */
/* Exécution                                                           */
/* ------------------------------------------------------------------ */

const titresVus = new Map();

for (const chemin of routes) {
  const res = await fetch(BASE + chemin, { redirect: "follow" });
  const html = await res.text();
  const p = auditerHtml(chemin, html, res.status);
  resultats.push(p);

  if (p.statut === 200 && p.titre) {
    const doublons = titresVus.get(p.titre) ?? [];
    doublons.push(chemin);
    titresVus.set(p.titre, doublons);
  }
  for (const h of p.liensInternes) liensInternesMorts.set(h, [...(liensInternesMorts.get(h) ?? []), chemin]);
}

// liens internes qui n'existent pas (404)
const liensUniques = [...liensInternesMorts.keys()];
const liensMorts = [];
for (const h of liensUniques) {
  if (resultats.some((r) => r.chemin === h)) continue; // déjà testé
  const r = await fetch(BASE + h, { redirect: "follow" });
  if (r.status >= 400) liensMorts.push({ h, statut: r.status, depuis: liensInternesMorts.get(h).slice(0, 3) });
}

// ---- fichiers de site ----
const fichierSite = async (chemin) => {
  const r = await fetch(BASE + chemin);
  return {
    chemin,
    statut: r.status,
    contenu: r.status === 200 ? (await r.text()).slice(0, 400) : null,
  };
};

const robots = await fichierSite("/robots.txt");
const sitemap = await fichierSite("/sitemap.xml");
const favicon = await fichierSite("/icon.svg"); // favicon moderne (SVG)

// couverture du sitemap
let urlsSitemap = [];
if (sitemap.statut === 200) {
  urlsSitemap = [...sitemap.contenu.matchAll(/<loc>([\s\S]*?)<\/loc>/g)].map((m) =>
    m[1].replace(/^https?:\/\/[^/]+/, "")
  );
  const raw = await (await fetch(BASE + "/sitemap.xml")).text();
  urlsSitemap = [...raw.matchAll(/<loc>([\s\S]*?)<\/loc>/g)].map((m) =>
    m[1].replace(/^https?:\/\/[^/]+/, "")
  );
}
// les pages noindex sont volontairement absentes du sitemap
const routesNonDansSitemap = routes.filter(
  (r) =>
    !urlsSitemap.includes(r) &&
    !(resultats.find((x) => x.chemin === r) ?? {}).noindex
);
const anciennesRoutesDansSitemap = routesLegacy.filter((r) => urlsSitemap.includes(r));

/* ------------------------------------------------------------------ */
/* Rapport                                                             */
/* ------------------------------------------------------------------ */

console.log(`\n=== AUDIT SEO — ${BASE} ===\n`);

const pagesAvecProblemes = resultats.filter((p) => p.statut === 200 && p.problemes.length > 0);
const pagesMortes = resultats.filter((p) => p.statut >= 400);

console.log(`Pages testées : ${resultats.length}`);
console.log(`Pages OK (200) : ${resultats.filter((p) => p.statut === 200).length}`);
console.log(`Pages mortes : ${pagesMortes.length}`);
pagesMortes.forEach((p) => console.log(`   ✗ ${p.chemin} → ${p.statut}`));

console.log(`\n--- Fichiers de site ---`);
console.log(`robots.txt   : ${robots.statut === 200 ? "✅ présent" : "❌ MANQUANT (statut " + robots.statut + ")"}`);
console.log(`sitemap.xml  : ${sitemap.statut === 200 ? "✅ présent (" + urlsSitemap.length + " URL)" : "❌ MANQUANT (statut " + sitemap.statut + ")"}`);
console.log(`favicon (svg): ${favicon.statut === 200 ? "✅ présent" : "⚠️ absent (statut " + favicon.statut + ")"}`);
console.log(
  anciennesRoutesDansSitemap.length
    ? `⚠️ anciennes URL encore dans le sitemap : ${anciennesRoutesDansSitemap.join(", ")}`
    : `Anciennes URL de catalogue dans le sitemap : 0/${routesLegacy.length}`,
);
if (sitemap.statut === 200 && routesNonDansSitemap.length) {
  console.log(`\nRoutes ABSENTES du sitemap (${routesNonDansSitemap.length}) :`);
  routesNonDansSitemap.forEach((r) => console.log(`   - ${r}`));
}

console.log(`\n--- Liens internes morts (${liensMorts.length}) ---`);
liensMorts.forEach((l) => console.log(`   ✗ ${l.h} → ${l.statut} (depuis ${l.depuis.join(", ")})`));

const titresEnDoublon = [...titresVus.entries()].filter(([, v]) => v.length > 1);
console.log(`\n--- Titres <title> en double (${titresEnDoublon.length}) ---`);
titresEnDoublon.forEach(([t, pages]) => console.log(`   ✗ "${t}" → ${pages.join(" , ")}`));

console.log(`\n--- Pages avec problèmes SEO (${pagesAvecProblemes.length}) ---`);
for (const p of pagesAvecProblemes) {
  console.log(`\n${p.chemin}`);
  for (const pb of p.problemes) console.log(`   • ${pb}`);
}

// résumé chiffré
const compte = (k) => pagesAvecProblemes.filter((p) => p.problemes.some((x) => x.startsWith(k))).length;
console.log(`\n=== RÉSUMÉ ===`);
console.log(`pas de canonical        : ${resultats.filter((p) => p.statut === 200 && !p.noindex && !p.canonical).length}`);
console.log(`pas d'og:image          : ${resultats.filter((p) => p.statut === 200 && !p.ogImage).length}`);
console.log(`pas d'og:title          : ${resultats.filter((p) => p.statut === 200 && !p.ogTitre).length}`);
console.log(`pas de JSON-LD          : ${resultats.filter((p) => p.statut === 200 && p.jsonLd === 0).length}`);
console.log(`images sans alt         : ${resultats.reduce((s, p) => s + p.imagesSansAlt, 0)} image(s) au total concernées`);
console.log(`\nRapport terminé.`);
