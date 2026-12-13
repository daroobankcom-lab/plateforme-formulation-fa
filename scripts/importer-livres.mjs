#!/usr/bin/env node
// scripts/importer-livres.mjs — Importe les 52 volumes de content/livres dans data/books.json
// Crée un ZIP par volume (livre.html + images) dans content/books/<slug>/

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { execSync } from "node:child_process";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIVRES_DIR = path.join(ROOT, "content", "livres");
const BOOKS_JSON = path.join(ROOT, "data", "books.json");
const CONTENT_BOOKS = path.join(ROOT, "content", "books");

// Prix par défaut en toman (modifiable)
const PRIX_DEFAUT = 190000;

// Palette de couleurs (rotation)
const COULEURS = ["laiton", "pin", "argile", "prune", "sauge", "encre"];

function lireMeta(slug) {
  const metaPath = path.join(LIVRES_DIR, slug, "meta.json");
  if (!fs.existsSync(metaPath)) return null;
  try {
    return JSON.parse(fs.readFileSync(metaPath, "utf8").replace(/^\uFEFF/, ""));
  } catch {
    return null;
  }
}

function creerZip(slug) {
  const srcDir = path.join(LIVRES_DIR, slug);
  const dstDir = path.join(CONTENT_BOOKS, slug);
  const zipName = `${slug}.zip`;
  const zipPath = path.join(dstDir, zipName);

  if (!fs.existsSync(dstDir)) fs.mkdirSync(dstDir, { recursive: true });

  // Fichiers à inclure dans le ZIP
  const fichiers = ["livre.html", "images", "chapitres"].filter((f) =>
    fs.existsSync(path.join(srcDir, f))
  );

  if (fichiers.length === 0) return null;

  // Créer le ZIP avec tar + gzip (disponible sur Linux/macOS/Windows WSL)
  try {
    const cmd = `cd "${srcDir}" && tar -czf "${zipPath}" ${fichiers.join(" ")}`;
    execSync(cmd, { stdio: "pipe" });
    return zipName;
  } catch (e) {
    console.error(`  ⚠️  ZIP échoué pour ${slug}: ${e.message}`);
    return null;
  }
}

function genererResume(meta) {
  const cible = meta.cible || "فرمولاتورها و علاقه‌مندان";
  const objectif = meta.objectifPages || "۱۳۰ صفحه";
  return `${meta.sousTitre}\n\nمناسب برای: ${cible}\n\n${objectif}`;
}

function genererSommaire(meta, slug) {
  if (!meta.chapitres || !Array.isArray(meta.chapitres)) return [];
  
  return meta.chapitres.map((chapitre) => {
    // Essayer de lire le vrai titre depuis le fichier .md
    const cheminFichier = path.join(LIVRES_DIR, slug, chapitre);
    if (fs.existsSync(cheminFichier)) {
      try {
        const contenu = fs.readFileSync(cheminFichier, "utf8").replace(/^\uFEFF/, "");
        const lignes = contenu.split("\n");
        // Chercher la première ligne qui commence par #
        for (const ligne of lignes) {
          const trimmed = ligne.trim();
          if (trimmed.startsWith("# ")) {
            return trimmed.replace(/^#\s+/, "");
          }
        }
      } catch {}
    }
    
    // Fallback : utiliser le nom du fichier
    const nom = path.basename(chapitre, ".md");
    return nom.replace(/^\d+-/, "").replace(/-/g, " ");
  }).filter(titre => titre && titre.trim());
}

function main() {
  console.log("📚 Import des 52 volumes dans le catalogue...\n");

  // Lire books.json existant
  let livres = [];
  if (fs.existsSync(BOOKS_JSON)) {
    try {
      livres = JSON.parse(fs.readFileSync(BOOKS_JSON, "utf8").replace(/^\uFEFF/, ""));
      console.log(`  ✓ ${livres.length} livres existants dans books.json\n`);
    } catch {}
  }

  // Backup
  if (fs.existsSync(BOOKS_JSON)) {
    const backup = BOOKS_JSON + ".backup-" + Date.now();
    fs.copyFileSync(BOOKS_JSON, backup);
    console.log(`  ✓ Backup: ${path.basename(backup)}\n`);
  }

  // Lister tous les volumes
  const slugs = fs.readdirSync(LIVRES_DIR).filter((d) => {
    const p = path.join(LIVRES_DIR, d);
    return fs.statSync(p).isDirectory() && fs.existsSync(path.join(p, "meta.json"));
  });

  console.log(`  → ${slugs.length} volumes trouvés dans content/livres\n`);

  // Traiter chaque volume
  let ajoutes = 0;
  let zipsCrees = 0;
  for (let i = 0; i < slugs.length; i++) {
    const slug = slugs[i];
    const meta = lireMeta(slug);
    if (!meta) continue;

    // Vérifier si le ZIP existe déjà
    const zipPath = path.join(CONTENT_BOOKS, slug, `${slug}.zip`);
    const zipExiste = fs.existsSync(zipPath);

    // Créer le ZIP s'il n'existe pas
    let fichier = null;
    if (!zipExiste) {
      fichier = creerZip(slug);
      if (fichier) {
        zipsCrees++;
        console.log(`  📦 ${i + 1}/${slugs.length} ${slug} → ${fichier}`);
      }
    } else {
      fichier = `${slug}.zip`;
      console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} (ZIP existant)`);
    }

    if (!fichier) {
      console.log(`  ⚠️  ${i + 1}/${slugs.length} ${slug} (pas de livre.html)`);
      continue;
    }

    // Vérifier si déjà présent dans books.json
    if (livres.some((l) => l.slug === slug)) {
      continue;
    }

    // Construire l'entrée
    const couleur = COULEURS[i % COULEURS.length];
    
    // Vérifier si un PDF existe dans exports/
    const pdfPath = path.join(LIVRES_DIR, slug, "exports", `${slug}.pdf`);
    const pdfExiste = fs.existsSync(pdfPath);
    if (pdfExiste && slug !== "saboon-sard-sonati-fa" && slug !== "shampoo-zed-shure-fa") {
      // Copier le PDF vers content/books/[slug]/
      const destDir = path.join(CONTENT_BOOKS, slug);
      if (!fs.existsSync(destDir)) {
        fs.mkdirSync(destDir, { recursive: true });
      }
      const destPdf = path.join(destDir, `${slug}.pdf`);
      fs.copyFileSync(pdfPath, destPdf);
      fichier = `${slug}.pdf`;
      console.log(`  📄 ${slug} → PDF copié`);
    }
    
    // Vérifier si une couverture existe
    const coverDir = path.join(LIVRES_DIR, slug, "images", "couverture");
    let couverture = null;
    if (fs.existsSync(coverDir)) {
      const coverFiles = fs.readdirSync(coverDir).filter(f => f.match(/\.(jpg|png)$/i));
      if (coverFiles.length > 0) {
        couverture = `/api/covers/${slug}`;
      }
    }
    
    const entree = {
      slug: meta.slug || slug,
      titre: meta.titre,
      sousTitre: meta.sousTitre || "",
      auteur: meta.auteur || "گروه آموزشی زیبولوژی",
      resume: genererResume(meta),
      description: `${meta.titre}\n\n${meta.sousTitre}\n\n${meta.cible || ""}`,
      sommaire: genererSommaire(meta, slug),
      prix: PRIX_DEFAUT,
      pages: meta.stats?.pagesEstimees || 130,
      format: pdfExiste ? "PDF" : "ZIP (HTML + images)",
      couleur,
      fichier,
      couverture,
      publie: true,
      maj: new Date().toISOString(),
    };

    livres.push(entree);
    ajoutes++;
    console.log(`  ✓ ${i + 1}/${slugs.length} ${slug} → ${fichier}`);
  }

  // Trier par titre
  livres.sort((a, b) => a.titre.localeCompare(b.titre, "fa"));

  // Écrire
  fs.writeFileSync(BOOKS_JSON, JSON.stringify(livres, null, 2), "utf8");

  console.log(`\n✅ Terminé : ${ajoutes} livres ajoutés au catalogue, ${zipsCrees} ZIP créés, ${livres.length} total dans books.json`);
  console.log(`   Prochaine étape : docker compose up -d --build\n`);
}

main();
