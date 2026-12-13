#!/usr/bin/env node
// scripts/generer-pdfs.mjs — Génère des PDF à partir des livres HTML

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIVRES_DIR = path.join(ROOT, "content", "livres");
const BOOKS_DIR = path.join(ROOT, "content", "books");
const BOOKS_JSON = path.join(ROOT, "data", "books.json");

async function genererPDF(slug) {
  const livreDir = path.join(LIVRES_DIR, slug);
  const htmlPath = path.join(livreDir, "livre.html");
  
  if (!fs.existsSync(htmlPath)) {
    console.log(`  ⚠️  ${slug} : livre.html non trouvé`);
    return null;
  }

  const outputDir = path.join(BOOKS_DIR, slug);
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }
  
  const pdfPath = path.join(outputDir, `${slug}.pdf`);
  
  try {
    const browser = await puppeteer.launch({
      headless: "new",
      args: ["--no-sandbox", "--disable-setuid-sandbox"],
    });
    
    const page = await browser.newPage();
    
    // Charger le fichier HTML
    const htmlContent = fs.readFileSync(htmlPath, "utf8");
    await page.setContent(htmlContent, {
      waitUntil: "networkidle0",
      timeout: 60000,
    });
    
    // Générer le PDF
    await page.pdf({
      path: pdfPath,
      format: "A4",
      printBackground: true,
      margin: {
        top: "20mm",
        right: "15mm",
        bottom: "20mm",
        left: "15mm",
      },
      displayHeaderFooter: true,
      headerTemplate: "<div></div>",
      footerTemplate: `
        <div style="font-size: 10px; text-align: center; width: 100%; color: #666;">
          <span class="pageNumber"></span> / <span class="totalPages"></span>
        </div>
      `,
    });
    
    await browser.close();
    
    return `${slug}.pdf`;
  } catch (e) {
    console.log(`  ✗ ${slug} : erreur lors de la génération PDF - ${e.message}`);
    return null;
  }
}

async function main() {
  console.log("📚 Génération des PDF à partir des livres HTML...\n");
  
  // Lire books.json
  let livres = [];
  if (fs.existsSync(BOOKS_JSON)) {
    try {
      livres = JSON.parse(fs.readFileSync(BOOKS_JSON, "utf8").replace(/^\uFEFF/, ""));
      console.log(`  ✓ ${livres.length} livres dans books.json\n`);
    } catch (e) {
      console.log(`  ✗ Erreur de lecture books.json: ${e.message}`);
      return;
    }
  }

  // Lister tous les volumes
  const slugs = fs.readdirSync(LIVRES_DIR).filter((d) => {
    const p = path.join(LIVRES_DIR, d);
    return fs.statSync(p).isDirectory() && fs.existsSync(path.join(p, "livre.html"));
  });

  console.log(`  → ${slugs.length} volumes avec livre.html trouvés\n`);

  // Générer les PDF
  let generes = 0;
  for (let i = 0; i < slugs.length; i++) {
    const slug = slugs[i];
    if (slug === "saboon-sard-sonati-fa" || slug === "grooming-mardane-fa" || slug === "shampoo-zed-shure-fa") {
      const officiel = path.join(LIVRES_DIR, slug, `${slug}.pdf`);
      if (fs.existsSync(officiel)) {
        console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} (édition officielle versionnée ; générateur dédié)`);
      } else {
        console.log(`  ✗ ${i + 1}/${slugs.length} ${slug} (édition officielle absente ; générer et valider un candidat dédié)`);
      }
      continue;
    }
    const pdfPath = path.join(BOOKS_DIR, slug, `${slug}.pdf`);
    
    // Vérifier si le PDF existe déjà
    if (fs.existsSync(pdfPath)) {
      console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} (PDF existant)`);
      continue;
    }
    
    console.log(`  📄 ${i + 1}/${slugs.length} ${slug} → génération PDF...`);
    const fichier = await genererPDF(slug);
    
    if (fichier) {
      generes++;
      console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} → ${fichier}`);
      
      // Mettre à jour books.json
      const livreIndex = livres.findIndex(l => l.slug === slug);
      if (livreIndex !== -1) {
        livres[livreIndex].fichier = fichier;
        livres[livreIndex].format = "PDF";
      }
    }
  }

  // Écrire books.json mis à jour
  fs.writeFileSync(BOOKS_JSON, JSON.stringify(livres, null, 2), "utf8");

  console.log(`\n✅ Terminé : ${generes} PDF générés, ${livres.length} livres dans books.json`);
  console.log(`   Prochaine étape : docker compose up -d --build\n`);
}

main().catch(console.error);
