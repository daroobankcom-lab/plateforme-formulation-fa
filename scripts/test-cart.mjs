#!/usr/bin/env node
// scripts/test-cart.mjs — Test du système de panier pour diagnostiquer le bug

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");

console.log("🔍 Test du système de panier...\n");

// 1. Vérifier AUTH_SECRET
console.log("1. Vérification AUTH_SECRET :");
const envPath = path.join(ROOT, ".env");
if (fs.existsSync(envPath)) {
  const envContent = fs.readFileSync(envPath, "utf8");
  const authSecretMatch = envContent.match(/^AUTH_SECRET=(.+)$/m);
  if (authSecretMatch) {
    const secret = authSecretMatch[1].trim();
    console.log(`   ✓ AUTH_SECRET défini (${secret.length} caractères)`);
    if (secret.length < 32) {
      console.log(`   ⚠️  AUTH_SECRET trop court (min 32 caractères)`);
    }
  } else {
    console.log(`   ✗ AUTH_SECRET non trouvé dans .env`);
  }
} else {
  console.log(`   ✗ Fichier .env non trouvé`);
}

// 2. Vérifier books.json
console.log("\n2. Vérification books.json :");
const booksPath = path.join(ROOT, "data", "books.json");
if (fs.existsSync(booksPath)) {
  try {
    const books = JSON.parse(fs.readFileSync(booksPath, "utf8").replace(/^\uFEFF/, ""));
    console.log(`   ✓ books.json trouvé (${books.length} livres)`);
    
    // Vérifier les 3 premiers livres
    books.slice(0, 3).forEach((book, i) => {
      console.log(`   ${i + 1}. ${book.slug} - publie: ${book.publie}, fichier: ${book.fichier}`);
    });
  } catch (e) {
    console.log(`   ✗ Erreur de lecture: ${e.message}`);
  }
} else {
  console.log(`   ✗ books.json non trouvé`);
}

// 3. Vérifier data/carts.json
console.log("\n3. Vérification data/carts.json :");
const cartsPath = path.join(ROOT, "data", "carts.json");
if (fs.existsSync(cartsPath)) {
  console.log(`   ✓ carts.json existe`);
} else {
  console.log(`   ℹ️  carts.json n'existe pas (sera créé au premier ajout)`);
}

// 4. Vérifier les fichiers ZIP
console.log("\n4. Vérification des fichiers ZIP :");
const contentBooksDir = path.join(ROOT, "content", "books");
if (fs.existsSync(contentBooksDir)) {
  const slugs = fs.readdirSync(contentBooksDir).filter(d => {
    const p = path.join(contentBooksDir, d);
    return fs.statSync(p).isDirectory();
  });
  console.log(`   ✓ ${slugs.length} dossiers dans content/books/`);
  
  // Vérifier les 3 premiers
  slugs.slice(0, 3).forEach((slug, i) => {
    const zipPath = path.join(contentBooksDir, slug, `${slug}.zip`);
    const zipExists = fs.existsSync(zipPath);
    console.log(`   ${i + 1}. ${slug} - ZIP: ${zipExists ? "✓" : "✗"}`);
  });
} else {
  console.log(`   ✗ content/books/ non trouvé`);
}

console.log("\n✅ Test terminé");
console.log("\nProchaine étape : tester l'ajout au panier dans le navigateur,");
console.log("puis vérifier les logs Docker :");
console.log("  docker logs formulation-fa --tail 50 | Select-String \"CART API\"");
