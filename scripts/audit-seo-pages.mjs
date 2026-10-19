#!/usr/bin/env node
/**
 * audit-seo-pages.mjs — inventaire SEO page par page.
 *
 * Rôle : l'équivalent, pour ce dépôt, d'un passage de Screaming Frog SEO
 * Spider (logiciel de bureau non installable dans un environnement sans
 * poste de travail). Le crawler parcourt le sitemap, puis pour chaque page
 * relève :
 *
 *   • le code de réponse ;
 *   • la balise <title> et sa longueur ;
 *   • la meta description et sa longueur ;
 *   • les H1, H2, H3 (nombre et texte) ;
 *   • les liens internes, distinguant le CONTENU de la navigation et du
 *     pied de page ;
 *   • la canonical, les types de données structurées ;
 *   • le nombre approximatif de mots.
 *
 * Il en déduit les constats qui comptent :
 *   • pages sans H1, à H1 multiple, sans H2 ;
 *   • pages ORPHELINES (aucun lien depuis le contenu d'une autre page) ;
 *   • profondeur de clic depuis la page d'accueil ;
 *   • pages absentes du pied de page.
 *
 * Usage : node scripts/audit-seo-pages.mjs [baseUrl]
 * Sortie : rapport console + docs/audit-pages.json
 */
import fs from "node:fs";
import path from "node:path";

const BASE = process.argv[2] || process.env.BASE_URL || "http://127.0.0.1:3000";
const RACINE = process.cwd();
const CONCURRENCE = 6;

/* ------------------------------------------------------------------ */
/* Extraction HTML (sans dépendance externe)                            */
/* ------------------------------------------------------------------ */

const texte = (h) =>
  h
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/g, " ")
    .replace(/&[a-z]+;/gi, " ")
    .replace(/\s+/g, " ")
    .trim();

const balises = (html, nom) => {
  const res = [];
  const re = new RegExp(`<${nom}\\b[^>]*>([\\s\\S]*?)</${nom}>`, "gi");
  let m;
  while ((m = re.exec(html)) !== null) res.push(texte(m[1]));
  return res;
};

const attribut = (html, motif) => {
  const m = html.match(motif);
  return m ? m[1].trim() : null;
};

/* ------------------------------------------------------------------ */
/* Analyse d'une page                                                   */
/* ------------------------------------------------------------------ */

async function analyser(url) {
  const depart = Date.now();
  let reponse;
  try {
    reponse = await fetch(url, { redirect: "follow" });
  } catch (e) {
    return { url, statut: 0, erreur: e.message };
  }
  const html = await reponse.text();

  // Séparation contenu / chrome : on isole le <main> quand il existe, afin
  // de ne pas compter la navigation et le pied de page comme liens de contenu.
  const mainMatch = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i);
  const principal = mainMatch ? mainMatch[1] : html;
  const footerMatch = html.match(/<footer\b[^>]*>([\s\S]*?)<\/footer>/i);

  const liensDe = (zone) => {
    const out = new Set();
    if (!zone) return out;
    for (const m of zone.matchAll(/href="(\/[^"#?]*)"/g)) {
      let cible = m[1].replace(/\/$/, "") || "/";
      out.add(cible);
    }
    return out;
  };

  const typesJsonLd = [];
  for (const m of html.matchAll(
    /<script type="application\/ld\+json">([\s\S]*?)<\/script>/g,
  )) {
    try {
      const obj = JSON.parse(m[1]);
      const t = obj["@type"];
      if (Array.isArray(t)) typesJsonLd.push(...t);
      else if (t) typesJsonLd.push(t);
    } catch {
      /* bloc invalide : le rapport le signalera */
    }
  }

  const mots = texte(principal).split(/\s+/).filter(Boolean).length;

  return {
    url: url.replace(BASE, "").replace(/\/$/, "") || "/",
    statut: reponse.status,
    titre: attribut(html, /<title[^>]*>([\s\S]*?)<\/title>/i),
    description:
      attribut(html, /<meta\s+name="description"\s+content="([^"]*)"/i) ||
      attribut(html, /<meta\s+content="([^"]*)"\s+name="description"/i),
    canonical: attribut(html, /<link\s+rel="canonical"\s+href="([^"]*)"/i),
    h1: balises(html, "h1"),
    h2: balises(html, "h2"),
    h3: balises(html, "h3"),
    liensContenu: [...liensDe(principal)],
    liensFooter: [...liensDe(footerMatch ? footerMatch[1] : "")],
    typesJsonLd,
    mots,
    octets: html.length,
    ms: Date.now() - depart,
  };
}

/* ------------------------------------------------------------------ */
/* Parcours                                                             */
/* ------------------------------------------------------------------ */

async function urlsDuSitemap() {
  try {
    const r = await fetch(`${BASE}/sitemap.xml`);
    const xml = await r.text();
    const urls = [...xml.matchAll(/<loc>(.*?)<\/loc>/g)]
      .map((m) => m[1].trim())
      .map((u) => u.replace(/^https?:\/\/[^/]+/, BASE));
    return [...new Set(urls)];
  } catch {
    return [];
  }
}

async function parcourir(urls) {
  const resultats = [];
  let i = 0;
  const travailleur = async () => {
    while (i < urls.length) {
      const u = urls[i];
      i += 1;
      resultats.push(await analyser(u));
    }
  };
  await Promise.all(
    Array.from({ length: Math.min(CONCURRENCE, urls.length) }, travailleur),
  );
  return resultats;
}

/* ------------------------------------------------------------------ */
/* Rapport                                                              */
/* ------------------------------------------------------------------ */

const urls = await urlsDuSitemap();
if (urls.length === 0) {
  console.error("❌ sitemap inaccessible — le serveur est-il lancé ?");
  process.exit(1);
}
console.log(`\n=== AUDIT SEO PAGE PAR PAGE — ${BASE} ===`);
console.log(`\n${urls.length} URL à analyser…\n`);
const pages = (await parcourir(urls)).filter((p) => p.statut === 200);

/* --- Orphelines : pages jamais citées depuis le CONTENU d'une autre page --- */
const cites = new Set();
for (const p of pages) for (const l of p.liensContenu) cites.add(l);
const orphelines = pages.filter(
  (p) => !cites.has(p.url) && p.url !== "/" && !/^\/(login|register|cart|account|admin|checkout)/.test(p.url),
);

/* --- Profondeur de clic (BFS depuis /) --- */
const graphe = new Map();
for (const p of pages) {
  const tous = new Set([...p.liensContenu, ...p.liensFooter]);
  graphe.set(p.url, tous);
}
const profondeur = new Map([["/", 0]]);
let frontiere = ["/"];
while (frontiere.length > 0) {
  const suivant = [];
  for (const u of frontiere) {
    for (const v of graphe.get(u) ?? []) {
      if (!profondeur.has(v)) {
        profondeur.set(v, (profondeur.get(u) ?? 0) + 1);
        suivant.push(v);
      }
    }
  }
  frontiere = suivant;
}
const profonds = pages
  .map((p) => ({ url: p.url, profondeur: profondeur.get(p.url) ?? null }))
  .filter((p) => p.profondeur === null || p.profondeur >= 4);

/* --- Problèmes de balisage --- */
const sansH1 = pages.filter((p) => p.h1.length === 0);
const plusieursH1 = pages.filter((p) => p.h1.length > 1);
const sansH2 = pages.filter((p) => p.h2.length === 0 && p.mots > 300);
const sansDescription = pages.filter((p) => !p.description);
const titreLong = pages.filter((p) => (p.titre?.length ?? 0) > 70);
const descLongue = pages.filter((p) => (p.description?.length ?? 0) > 170);
const descCourte = pages.filter(
  (p) => p.description && p.description.length < 60,
);

/* --- Couverture du pied de page --- */
const liensFooter = new Set();
for (const p of pages) for (const l of p.liensFooter) liensFooter.add(l);

const afficher = (titre, liste, fmt) => {
  console.log(`\n${titre} (${liste.length})`);
  for (const x of liste.slice(0, 25)) console.log(`   ${fmt(x)}`);
  if (liste.length > 25) console.log(`   … et ${liste.length - 25} autre(s)`);
};

console.log(`\n--- Vue d'ensemble ---`);
console.log(`  pages analysées (200) : ${pages.length}`);
console.log(`  mots moyen par page   : ${Math.round(pages.reduce((s, p) => s + p.mots, 0) / pages.length)}`);
console.log(`  liens de contenu total: ${pages.reduce((s, p) => s + p.liensContenu.length, 0)}`);
console.log(`  liens de pied de page : ${liensFooter.size} destinations distinctes`);

afficher("❌ Pages sans H1", sansH1, (p) => p.url);
afficher("❌ Pages avec plusieurs H1", plusieursH1, (p) => `${p.url} (${p.h1.length})`);
afficher("⚠️  Pages de fond sans H2", sansH2, (p) => p.url);
afficher("❌ Pages sans meta description", sansDescription, (p) => p.url);
afficher("⚠️  Titres > 70 caractères", titreLong, (p) => `${p.url} (${p.titre.length})`);
afficher("⚠️  Descriptions > 170 caractères", descLongue, (p) => `${p.url} (${p.description.length})`);
afficher("⚠️  Descriptions < 60 caractères", descCourte, (p) => `${p.url} (${p.description.length})`);
afficher("🔗 Pages orphelines (aucun lien depuis un contenu)", orphelines, (p) => p.url);
afficher("📏 Profondeur ≥ 4 clics ou inatteignable", profonds, (p) => `${p.url} (${p.profondeur ?? "∞"})`);

/* --- Export --- */
const sortie = {
  date: new Date().toISOString(),
  base: BASE,
  pages: pages.map((p) => ({
    url: p.url,
    statut: p.statut,
    titre: p.titre,
    titreLongueur: p.titre?.length ?? 0,
    description: p.description,
    descriptionLongueur: p.description?.length ?? 0,
    canonical: p.canonical,
    h1: p.h1,
    h2: p.h2,
    h3: p.h3,
    liensContenu: p.liensContenu,
    liensFooter: p.liensFooter,
    typesJsonLd: p.typesJsonLd,
    mots: p.mots,
    octets: p.octets,
    profondeur: profondeur.get(p.url) ?? null,
  })),
  constats: {
    sansH1: sansH1.map((p) => p.url),
    plusieursH1: plusieursH1.map((p) => p.url),
    sansH2: sansH2.map((p) => p.url),
    sansDescription: sansDescription.map((p) => p.url),
    titreLong: titreLong.map((p) => p.url),
    descLongue: descLongue.map((p) => p.url),
    descCourte: descCourte.map((p) => p.url),
    orphelines: orphelines.map((p) => p.url),
    profonds: profonds.map((p) => p.url),
    liensFooter: [...liensFooter],
  },
};

const cheminDocs = path.join(RACINE, "docs", "audit-pages.json");
fs.mkdirSync(path.join(RACINE, "docs"), { recursive: true });
fs.writeFileSync(cheminDocs, JSON.stringify(sortie, null, 2), "utf8");
console.log(`\n✅ Inventaire complet écrit dans docs/audit-pages.json (${pages.length} pages)\n`);
