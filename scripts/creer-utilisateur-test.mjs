#!/usr/bin/env node
// scripts/creer-utilisateur-test.mjs — Crée un utilisateur de test pour tester
// le parcours d'achat.
//
// Depuis la migration PostgreSQL (2026-11) : le compte est créé dans la table
// `comptes` via le VRAI code de lib/users.ts (compilé à la volée), donc la
// même validation et le même hachage scrypt que l'application.
//
// Prérequis : DATABASE_URL dans l'environnement (ou .env chargé).
//   • Dans le compose dev  : docker compose exec web node scripts/creer-utilisateur-test.mjs
//   • Sur le serveur       : docker exec zibology-production node scripts/creer-utilisateur-test.mjs
//   • Depuis l'hôte (dev)  : DATABASE_URL=postgresql://zibology:...@127.0.0.1:5432/zibology node scripts/…

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const racine = path.join(__dirname, "..");

const require = createRequire(path.join(racine, "package.json"));

// Identifiants de test
const TEST_USER = {
  name: "Utilisateur Test",
  email: "test@example.com",
  password: "test123",
};

async function main() {
  if (!process.env.DATABASE_URL) {
    console.error("✘ DATABASE_URL n'est pas défini.");
    console.error("  Lancez le script DANS le conteneur web (il hérite du .env) :");
    console.error("    docker compose exec web node scripts/creer-utilisateur-test.mjs");
    process.exit(1);
  }

  console.log("👤 Création d'un utilisateur de test (PostgreSQL)...\n");

  // Compilation à la volée de lib/users.ts (+ db.ts, auth.ts) en CommonJS,
  // dans un dossier temporaire SOUS la racine pour que require("pg") trouve
  // node_modules du projet.
  const sortie = path.join(racine, ".compile-tmp");
  fs.rmSync(sortie, { recursive: true, force: true });
  try {
    execFileSync(
      process.execPath,
      [
        path.join(racine, "node_modules", "typescript", "bin", "tsc"),
        path.join(racine, "lib", "users.ts"),
        "--outDir", sortie,
        "--module", "commonjs",
        "--target", "es2022",
        "--skipLibCheck",
        "--esModuleInterop",
      ],
      { stdio: "pipe" },
    );
    const users = require(path.join(sortie, "users.js"));

    const existant = await users.trouverCompte(TEST_USER.email);
    if (existant) {
      console.log(`  ⚠️  L'utilisateur ${TEST_USER.email} existe déjà (table comptes).`);
      console.log(`  Pour le recréer, supprimez-le d'abord côté base de données.\n`);
      return;
    }

    const compte = await users.creerCompte(TEST_USER.name, TEST_USER.email, TEST_USER.password);
    console.log(`  ✅ Utilisateur créé !  id=${compte.id}\n`);
    console.log(`  📧 Email:    ${TEST_USER.email}`);
    console.log(`  🔑 Password: ${TEST_USER.password}`);
    console.log(`  👤 Name:     ${TEST_USER.name}\n`);
    console.log(`  Vous pouvez maintenant :`);
    console.log(`  1. Aller sur http://localhost:3000/login`);
    console.log(`  2. Vous connecter avec ces identifiants`);
    console.log(`  3. Acheter un livre (mode démo, pas de paiement réel)`);
    console.log(`  4. Vérifier dans http://localhost:3000/account que le livre apparaît\n`);
  } catch (e) {
    console.error("  ✘ échec :", e.stdout?.toString() || e.message);
    process.exit(1);
  } finally {
    fs.rmSync(sortie, { recursive: true, force: true });
  }
}

main();
