#!/usr/bin/env node
// scripts/creer-utilisateur-test.mjs — Crée un utilisateur de test pour tester le parcours d'achat

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import crypto from "node:crypto";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const USERS_JSON = path.join(ROOT, "data", "users.json");

// Identifiants de test
const TEST_USER = {
  name: "Utilisateur Test",
  email: "test@example.com",
  password: "test123",
};

function hacherMotDePasse(motDePasse) {
  const sel = crypto.randomBytes(16);
  const empreinte = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
  return "scrypt$" + sel.toString("hex") + "$" + empreinte.toString("hex");
}

function main() {
  console.log("👤 Création d'un utilisateur de test...\n");

  // Lire users.json existant
  let users = [];
  if (fs.existsSync(USERS_JSON)) {
    try {
      users = JSON.parse(fs.readFileSync(USERS_JSON, "utf8").replace(/^\uFEFF/, ""));
      console.log(`  ✓ ${users.length} utilisateurs existants\n`);
    } catch {}
  }

  // Vérifier si l'utilisateur de test existe déjà
  const existant = users.find((u) => u.email === TEST_USER.email);
  if (existant) {
    console.log(`  ⚠️  L'utilisateur ${TEST_USER.email} existe déjà`);
    console.log(`  Pour le recréer, supprimez-le d'abord dans data/users.json\n`);
    return;
  }

  // Créer le compte
  const compte = {
    id: "usr_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
    name: TEST_USER.name,
    email: TEST_USER.email,
    password: hacherMotDePasse(TEST_USER.password),
    role: "student",
    createdAt: new Date().toISOString(),
  };

  users.push(compte);
  fs.writeFileSync(USERS_JSON, JSON.stringify(users, null, 2), "utf8");

  console.log(`  ✅ Utilisateur créé avec succès !\n`);
  console.log(`  📧 Email:    ${TEST_USER.email}`);
  console.log(`  🔑 Password: ${TEST_USER.password}`);
  console.log(`  👤 Name:     ${TEST_USER.name}\n`);
  console.log(`  Vous pouvez maintenant :`);
  console.log(`  1. Aller sur http://localhost:3000/login`);
  console.log(`  2. Vous connecter avec ces identifiants`);
  console.log(`  3. Acheter un livre (mode démo, pas de paiement réel)`);
  console.log(`  4. Vérifier dans http://localhost:3000/account que le livre apparaît\n`);
}

main();
