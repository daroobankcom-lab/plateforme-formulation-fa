#!/usr/bin/env node
// scripts/generer-pdf-docker.mjs — Génère les PDF en utilisant Docker (alternative si Chrome n'est pas installé)

import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");

console.log("🐳 Génération des PDF avec Docker...\n");

// Vérifier que Docker est installé
try {
  execSync("docker --version", { stdio: "pipe" });
  console.log("  ✓ Docker détecté\n");
} catch {
  console.log("  ✗ Docker non trouvé. Installez Docker Desktop.");
  process.exit(1);
}

// Créer un Dockerfile temporaire pour la génération de PDF
const dockerfile = `
FROM node:22-alpine

# Installer Chromium
RUN apk add --no-cache chromium

# Installer les dépendances
WORKDIR /app
COPY package*.json ./
RUN npm install --no-audit --no-fund

# Copier le code
COPY . .

# Commande par défaut
CMD ["node", "scripts/generer-tous-pdf.mjs"]
`;

const dockerfilePath = path.join(ROOT, "Dockerfile.pdf");
fs.writeFileSync(dockerfilePath, dockerfile);

console.log("  📦 Construction de l'image Docker...");

try {
  // Construire l'image
  execSync("docker build -f Dockerfile.pdf -t pdf-generator .", {
    cwd: ROOT,
    stdio: "inherit",
  });

  console.log("\n  🚀 Génération des PDF...");

  // Exécuter le conteneur
  execSync(`docker run --rm -v ${ROOT}:/app pdf-generator`, {
    cwd: ROOT,
    stdio: "inherit",
  });

  console.log("\n✅ PDF générés avec succès !");
} catch (e) {
  console.error("\n✗ Erreur lors de la génération:", e.message);
  process.exit(1);
} finally {
  // Nettoyer
  fs.unlinkSync(dockerfilePath);
}

console.log("\nProchaine étape : docker compose up -d --build\n");
