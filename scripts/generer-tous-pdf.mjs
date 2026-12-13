#!/usr/bin/env node
// scripts/generer-tous-pdf.mjs — Génère les PDF fidèles (A4, RTL, images, SVG, tableaux, signets) pour tous les livres

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIVRES_DIR = path.join(ROOT, "content", "livres");
const BOOKS_DIR = path.join(ROOT, "content", "books");
const BOOKS_JSON = path.join(ROOT, "data", "books.json");

function loadFontFace(weight) {
  const fontPath = path.join(
    ROOT,
    "node_modules",
    "@fontsource",
    "vazirmatn",
    "files",
    `vazirmatn-arabic-${weight}-normal.woff2`
  );
  if (!fs.existsSync(fontPath)) return "";
  const font = fs.readFileSync(fontPath).toString("base64");
  return `@font-face { font-family: "Vazirmatn"; font-style: normal; font-weight: ${weight}; font-display: block; src: url(data:font/woff2;base64,${font}) format("woff2"); }`;
}

const PERSIAN_FONT_CSS = [400, 700].map(loadFontFace).filter(Boolean).join("\n");

const DEMO_MAP = {
  "complete-guide-cosmetic-formulation": "formulation-cosmetique-fa",
  "handmade-soap-making": "saboon-sard-sonati-fa",
  "stable-emulsions-lab-notebook": "emulsionha-paedari-fa",
};

async function genererPDF(browser, slug) {
  const livreDir = path.join(LIVRES_DIR, slug);
  const htmlPath = path.join(livreDir, "livre.html");
  const metaPath = path.join(livreDir, "meta.json");

  if (!fs.existsSync(htmlPath)) {
    return { success: false, error: "livre.html non trouvé" };
  }

  const meta = fs.existsSync(metaPath)
    ? JSON.parse(fs.readFileSync(metaPath, "utf8").replace(/^\uFEFF/, ""))
    : { titre: slug, auteur: "گروه آموزشی زیبولوژی", langue: "fa" };

  const isRtl = (meta.langue || "fa") !== "fr";
  const footerRule = isRtl
    ? `content: "صفحه " counter(page) " از " counter(pages); font-family: Vazirmatn, Tahoma, sans-serif;`
    : `content: "Page " counter(page) " / " counter(pages); font-family: Georgia, serif;`;

  const outputDir = path.join(BOOKS_DIR, slug);
  fs.mkdirSync(outputDir, { recursive: true });
  const pdfPath = path.join(outputDir, `${slug}.pdf`);

  const page = await browser.newPage();
  try {
    // Ouvrir via file:// pour résoudre toutes les images (couverture, photos, SVG)
    await page.goto("file://" + htmlPath, {
      waitUntil: "networkidle0",
      timeout: 60000,
    });

    const pageInfo = await page.evaluate(async () => {
      await document.fonts.ready;
      const imgs = Array.from(document.images);
      await Promise.all(
        imgs.map((img) =>
          img.complete
            ? Promise.resolve()
            : new Promise((resolve) => {
                img.onload = img.onerror = resolve;
              })
        )
      );

      const tocLinks = Array.from(document.querySelectorAll(".toc ol li a"));
      const chapterH1s = Array.from(document.querySelectorAll("body > h1"));
      const tocTitles = [];
      tocLinks.forEach((a, idx) => {
        tocTitles.push((a.textContent || "").trim());
        if (chapterH1s[idx]) {
          const safeId = "chap-" + idx;
          a.setAttribute("href", "#" + safeId);
          chapterH1s[idx].setAttribute("id", safeId);
        }
      });

      return { tocTitles };
    });

    await page.addStyleTag({
      content: `
        ${isRtl ? PERSIAN_FONT_CSS : ""}
        @page {
          size: A4;
          margin: 22mm 20mm;
          @bottom-center {
            ${footerRule}
            font-size: 9pt;
            color: #5b6b64;
          }
        }
        @page :first {
          @bottom-center {
            content: none;
          }
        }
        @media print {
          .couverture {
            min-height: 0 !important;
            max-height: 245mm !important;
            padding-top: 6mm !important;
            page-break-inside: avoid !important;
            break-inside: avoid !important;
            page-break-after: always !important;
            break-after: page !important;
          }
          .couverture img {
            max-height: 150mm !important;
            width: auto !important;
            margin: 0 auto 14px !important;
          }
          .couverture h1, .page-titre h1, .toc h1 {
            page-break-before: auto !important;
            break-before: auto !important;
            margin-top: 16px !important;
          }
          .page-titre {
            padding-top: 70mm !important;
            page-break-inside: avoid !important;
            break-inside: avoid !important;
          }
          h1, h2, h3 {
            page-break-after: avoid !important;
            break-after: avoid !important;
          }
          img, blockquote, tr {
            page-break-inside: avoid !important;
            break-inside: avoid !important;
          }
          thead {
            display: table-header-group !important;
          }
        }
      `,
    });
    await page.evaluate(() => document.fonts.ready);

    await page.pdf({
      path: pdfPath,
      format: "A4",
      printBackground: true,
      preferCSSPageSize: true,
      displayHeaderFooter: false,
    });

    return { success: true, path: pdfPath, tocTitles: pageInfo.tocTitles };
  } catch (e) {
    return { success: false, error: e.message };
  } finally {
    await page.close();
  }
}

async function main() {
  const Force = process.argv.includes("--force");
  const slugOption = process.argv.indexOf("--slug");
  const requestedSlug = slugOption >= 0 ? process.argv[slugOption + 1] : null;
  if (slugOption >= 0 && (!requestedSlug || requestedSlug.startsWith("--"))) {
    throw new Error("--slug doit être suivi du slug d’un livre source");
  }
  console.log(`📚 Génération des PDF ${requestedSlug ? `pour ${requestedSlug}` : "pour TOUS les livres"}...\n`);

  if (!fs.existsSync(BOOKS_JSON)) {
    console.log("  ✗ books.json non trouvé.");
    process.exit(1);
  }

  const livres = JSON.parse(fs.readFileSync(BOOKS_JSON, "utf8").replace(/^\uFEFF/, ""));
  const allSlugs = fs.readdirSync(LIVRES_DIR).filter((d) => {
    const p = path.join(LIVRES_DIR, d);
    return fs.statSync(p).isDirectory() && fs.existsSync(path.join(p, "livre.html"));
  }).sort();
  const slugs = requestedSlug ? allSlugs.filter((slug) => slug === requestedSlug) : allSlugs;
  if (requestedSlug && slugs.length === 0) {
    throw new Error(`livre source introuvable : ${requestedSlug}`);
  }
  if (requestedSlug === "saboon-sard-sonati-fa") {
    const officiel = path.join(LIVRES_DIR, requestedSlug, `${requestedSlug}.pdf`);
    if (!fs.existsSync(officiel)) throw new Error(`édition officielle absente ; utiliser scripts/generer-livre-saboon-sard-sonati-fa.mjs`);
    console.log(`  ✓ ${requestedSlug} (édition officielle versionnée ; aucun doublon ni catalogue modifié)`);
    return;
  }
  if (requestedSlug === "grooming-mardane-fa") {
    const officiel = path.join(LIVRES_DIR, requestedSlug, `${requestedSlug}.pdf`);
    if (!fs.existsSync(officiel)) throw new Error(`édition officielle absente ; générer et valider un candidat avec content/livres/${requestedSlug}/build.py`);
    console.log(`  ✓ ${requestedSlug} (édition scientifique versionnée ; générateur générique désactivé)`);
    return;
  }
  if (requestedSlug === "shampoo-zed-shure-fa") {
    const officiel = path.join(LIVRES_DIR, requestedSlug, `${requestedSlug}.pdf`);
    if (!fs.existsSync(officiel)) throw new Error(`édition officielle absente ; générer et valider un candidat avec content/livres/${requestedSlug}/build.py`);
    console.log(`  ✓ ${requestedSlug} (édition scientifique versionnée ; générateur générique désactivé)`);
    return;
  }

  const browser = await puppeteer.launch({
    executablePath: process.env.CHROME_EXECUTABLE_PATH || process.env.PUPPETEER_EXECUTABLE_PATH || undefined,
    headless: "new",
    args: ["--no-sandbox", "--disable-setuid-sandbox", "--allow-file-access-from-files", "--enable-local-file-accesses"],
  });

  let generes = 0;
  let erreurs = 0;

  for (let i = 0; i < slugs.length; i++) {
    const slug = slugs[i];
    if (slug === "saboon-sard-sonati-fa" || slug === "grooming-mardane-fa" || slug === "shampoo-zed-shure-fa") {
      const officiel = path.join(LIVRES_DIR, slug, `${slug}.pdf`);
      if (fs.existsSync(officiel)) {
        console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} (édition officielle versionnée)`);
        generes++;
      } else {
        console.log(`  ✗ ${i + 1}/${slugs.length} ${slug} (édition officielle absente ; génération candidate requise)`);
        erreurs++;
      }
      continue;
    }
    const pdfPath = path.join(BOOKS_DIR, slug, `${slug}.pdf`);

    if (slug === "retinol-fa") {
      console.log(`  ↪ ${i + 1}/${slugs.length} ${slug} (dedicated pipeline: npm run retinol:pdf)`);
      continue;
    }

    if (!Force && fs.existsSync(pdfPath) && fs.statSync(pdfPath).size > 50000) {
      console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} (PDF existant)`);
      generes++;
      continue;
    }

    process.stdout.write(`  📄 ${i + 1}/${slugs.length} ${slug} → génération...`);
    const result = await genererPDF(browser, slug);

    if (result.success) {
      generes++;
      console.log(` ✓`);
      const idx = livres.findIndex((l) => l.slug === slug);
      if (idx !== -1) {
        livres[idx].fichier = `${slug}.pdf`;
        livres[idx].format = "PDF";
        livres[idx].couverture = `/api/covers/${slug}`;
        if (result.tocTitles && result.tocTitles.length > 0) {
          livres[idx].sommaire = result.tocTitles;
        }
      }
    } else {
      erreurs++;
      console.log(` ✗ (${result.error})`);
    }
  }

  await browser.close();

  for (const [demoSlug, srcSlug] of Object.entries(DEMO_MAP)) {
    const srcPdf = path.join(BOOKS_DIR, srcSlug, `${srcSlug}.pdf`);
    if (fs.existsSync(srcPdf)) {
      const dstDir = path.join(BOOKS_DIR, demoSlug);
      fs.mkdirSync(dstDir, { recursive: true });
      fs.copyFileSync(srcPdf, path.join(dstDir, `${demoSlug}.pdf`));
    }
  }

  fs.writeFileSync(BOOKS_JSON, JSON.stringify(livres, null, 2) + "\n", "utf8");
  console.log(`\n✅ Terminé : ${generes} PDF prêts (${erreurs} erreurs).`);
}

main().catch((e) => {
  console.error("Erreur fatale:", e);
  process.exit(1);
});
