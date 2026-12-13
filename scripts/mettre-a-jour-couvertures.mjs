#!/usr/bin/env node
// scripts/mettre-a-jour-couvertures.mjs — Met à jour les couvertures et PDF dans books.json

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIVRES_DIR = path.join(ROOT, "content", "livres");
const BOOKS_DIR = path.join(ROOT, "content", "books");
const BOOKS_JSON = path.join(ROOT, "data", "books.json");

function main() {
  console.log("🔄 Mise à jour des couvertures et PDF dans books.json...\n");

  if (!fs.existsSync(BOOKS_JSON)) {
    console.log("❌ books.json non trouvé. Exécutez d'abord importer-livres.mjs");
    return;
  }

  const livres = JSON.parse(fs.readFileSync(BOOKS_JSON, "utf8").replace(/^\uFEFF/, ""));
  let couverturesAjoutees = 0;
  let pdfTrouves = 0;

  for (const livre of livres) {
    const slug = livre.slug;
    let modifie = false;

    // Vérifier si un PDF existe
    const pdfPath = path.join(LIVRES_DIR, slug, "exports", `${slug}.pdf`);
    if (slug !== "saboon-sard-sonati-fa" && slug !== "shampoo-zed-shure-fa" && fs.existsSync(pdfPath)) {
      // Copier le PDF vers content/books/[slug]/
      const destDir = path.join(BOOKS_DIR, slug);
      if (!fs.existsSync(destDir)) {
        fs.mkdirSync(destDir, { recursive: true });
      }
      const destPdf = path.join(destDir, `${slug}.pdf`);
      fs.copyFileSync(pdfPath, destPdf);
      
      livre.fichier = `${slug}.pdf`;
      livre.format = "PDF";
      pdfTrouves++;
      modifie = true;
      console.log(`  📄 ${slug} → PDF trouvé et copié`);
    }

    // Vérifier si une couverture existe
    const coverDir = path.join(LIVRES_DIR, slug, "images", "couverture");
    if (fs.existsSync(coverDir)) {
      const coverFiles = fs.readdirSync(coverDir).filter(f => f.match(/\.(jpg|png)$/i));
      if (coverFiles.length > 0 && !livre.couverture) {
        livre.couverture = `/api/covers/${slug}`;
        couverturesAjoutees++;
        modifie = true;
        console.log(`  🖼️  ${slug} → couverture ajoutée`);
      }
    }
  }

  // Sauvegarder
  fs.writeFileSync(BOOKS_JSON, JSON.stringify(livres, null, 2), "utf8");

  console.log(`\n✅ Terminé :`);
  console.log(`   ${couverturesAjoutees} couvertures ajoutées`);
  console.log(`   ${pdfTrouves} PDF trouvés et copiés`);
  console.log(`\nProchaine étape : docker compose up -d --build\n`);
}

main();
