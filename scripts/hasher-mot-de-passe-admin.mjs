#!/usr/bin/env node
/**
 * hasher-mot-de-passe-admin.mjs
 *
 * Génère la valeur de ADMIN_PASSWORD_HASH à coller dans le fichier `.env`.
 *
 * Usage :
 *   node scripts/hasher-mot-de-passe-admin.mjs "MonMotDePasseSecret"
 *
 * Le mot de passe est haché avec scrypt (sel aléatoire) : il n'apparaît
 * plus en clair dans la configuration du serveur.
 */
import crypto from "node:crypto";

const motDePasse = process.argv[2];

if (!motDePasse) {
  console.error("Usage : node scripts/hasher-mot-de-passe-admin.mjs \"<mot de passe>\"");
  process.exit(1);
}

if (motDePasse.length < 12) {
  console.error("⚠️  Mot de passe trop court : utilisez au moins 12 caractères.");
  process.exit(1);
}

const sel = crypto.randomBytes(16);
const empreinte = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
const hache = "scrypt$" + sel.toString("hex") + "$" + empreinte.toString("hex");

console.log("\nAjoutez cette ligne dans votre fichier .env :\n");
console.log("ADMIN_PASSWORD_HASH=" + hache);
console.log(
  "\n(Vous pouvez ensuite supprimer ou laisser ADMIN_PASSWORD : la version hachée est prioritaire.)\n",
);
