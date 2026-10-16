#!/usr/bin/env node
// scripts/generer-tous-pdf.mjs — Génère les PDF pour TOUS les livres

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIVRES_DIR = path.join(ROOT, "content", "livres");
const BOOKS_DIR = path.join(ROOT, "content", "books");
const BOOKS_JSON = path.join(ROOT, "data", "books.json");

async function genererPDF(browser, slug) {
  const livreDir = path.join(LIVRES_DIR, slug);
  const htmlPath = path.join(livreDir, "livre.html");
  
  if (!fs.existsSync(htmlPath)) {
    return { success: false, error: "livre.html non trouvé" };
  }

  const outputDir = path.join(BOOKS_DIR, slug);
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }
  
  const pdfPath = path.join(outputDir, `${slug}.pdf`);
  
  try {
    const page = await browser.newPage();
    
    // Charger le fichier HTML
    const htmlContent = fs.readFileSync(htmlPath, "utf8");
    await page.setContent(htmlContent, {
      waitUntil: "networkidle0",
      timeout: 60000,
    });
    
    // Attendre que les images soient chargées
    await page.evaluate(() => {
      return Promise.all(
        Array.from(document.images)
          .filter(img => !img.complete)
          .map(img => new Promise(resolve => {
            img.onload = img.onerror = resolve;
          }))
      );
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
        <div style="font-size: 10px; text-align: center; width: 100%; color: #666; font-family: 'Vazirmatn', sans-serif;">
          <span class="pageNumber"></span> / <span class="totalPages"></span>
        </div>
      `,
    });
    
    await page.close();
    
    return { success: true, path: pdfPath };
  } catch (e) {
    return { success: false, error: e.message };
  }
}

async function main() {
  console.log("📚 Génération des PDF pour TOUS les livres...\n");
  
  // Vérifier que Puppeteer peut trouver Chrome
  try {
    const browser = await puppeteer.launch({
      headless: "new",
      args: ["--no-sandbox", "--disable-setuid-sandbox"],
    });
    await browser.close();
    console.log("  ✓ Chrome/Chromium détecté\n");
  } catch (e) {
    console.log("  ✗ Chrome/Chromium non trouvé");
    console.log("\n  Pour installer Chrome pour Puppeteer, exécutez :");
    console.log("  npx puppeteer browsers install chrome\n");
    process.exit(1);
  }
  
  // Lire books.json
  if (!fs.existsSync(BOOKS_JSON)) {
    console.log("  ✗ books.json non trouvé. Exécutez d'abord importer-livres.mjs");
    process.exit(1);
  }
  
  const livres = JSON.parse(fs.readFileSync(BOOKS_JSON, "utf8").replace(/^\uFEFF/, ""));
  console.log(`  ✓ ${livres.length} livres dans books.json\n`);

  // Lister tous les volumes avec livre.html
  const slugs = fs.readdirSync(LIVRES_DIR).filter((d) => {
    const p = path.join(LIVRES_DIR, d);
    return fs.statSync(p).isDirectory() && fs.existsSync(path.join(p, "livre.html"));
  });

  console.log(`  → ${slugs.length} livres avec livre.html trouvés\n`);

  // Lancer le navigateur
  const browser = await puppeteer.launch({
    headless: "new",
    args: ["--no-sandbox", "--disable-setuid-sandbox"],
  });

  // Générer les PDF
  let generes = 0;
  let erreurs = 0;
  const debut = Date.now();
  
  for (let i = 0; i < slugs.length; i++) {
    const slug = slugs[i];
    const pdfPath = path.join(BOOKS_DIR, slug, `${slug}.pdf`);
    
    // Vérifier si le PDF existe déjà
    if (fs.existsSync(pdfPath)) {
      console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} (PDF existant)`);
      generes++;
      continue;
    }
    
    process.stdout.write(`  📄 ${i + 1}/${slugs.length} ${slug} → génération...`);
    const result = await genererPDF(browser, slug);
    
    if (result.success) {
      generes++;
      console.log(` ✓`);
      
      // Mettre à jour books.json
      const livreIndex = livres.findIndex(l => l.slug === slug);
      if (livreIndex !== -1) {
        livres[livreIndex].fichier = `${slug}.pdf`;
        livres[livreIndex].format = "PDF";
      }
    } else {
      erreurs++;
      console.log(` ✗ (${result.error})`);
    }
  }

  await browser.close();

  // Écrire books.json mis à jour
  fs.writeFileSync(BOOKS_JSON, JSON.stringify(livres, null, 2), "utf8");

  const duree = Math.round((Date.now() - debut) / 1000);
  
  console.log(`\n✅ Terminé en ${duree} secondes :`);
  console.log(`   ${generes} PDF générés avec succès`);
  if (erreurs > 0) {
    console.log(`   ${erreurs} erreurs`);
  }
  console.log(`   ${livres.length} livres mis à jour dans books.json`);
  console.log(`\nProchaine étape : docker compose up -d --build\n`);
}

main().catch(e => {
  console.error("Erreur fatale:", e);
  process.exit(1);
});
