#!/usr/bin/env node
/**
 * Garde-fous d'achat/téléchargement — assertions de stabilité sur le code.
 *
 * Les tests d'intégration (tests-securite.mjs) exigent un serveur live et une
 * base PostgreSQL ; ils ne tournent pas en CI. Ces vérifications lisent le
 * source des routes critiques et échouent si une propriété de sécurité
 * disparaît (ou est « améliorée » en silentant l'accès). Elles remplacent un
 * simple décompte de tests : chaque assertion est explicite.
 *
 * Il ne s'agit PAS d'une preuve fonctionnelle (pas d'HTTP, pas de base) mais
 * d'un filet anti-régression peu coûteux pour les cas limites du paiement.
 */
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
function src(relative) {
  return fs.readFileSync(path.join(repoRoot, relative), "utf8");
}

let assertions = 0;
function check(condition, message) {
  assert.ok(condition, message);
  assertions += 1;
}

/* 1) L'ancien achat direct ne doit plus jamais créer de droit. ------------ */
const purchase = src("app/api/purchase/route.ts");
check(/\{\s*status:\s*410/.test(purchase), "l'ancien /api/purchase doit répondre 410");
check(!/enregistrerAchat|marquerPaye/.test(purchase), "/api/purchase ne doit ni enregistrer ni marquer payé");

/* 2) Le callback ne peut rien écrire avant une vérification serveur. ------ */
const callback = src("app/api/payment/callback/route.ts");
check(
  /order\.email\s*!==\s*email\.trim\(\)\.toLowerCase\(\)/.test(callback),
  "le callback doit vérifier que la commande appartient au détenteur de la session",
);
check(
  callback.indexOf("verifierPaiement") >= 0 &&
    callback.indexOf("verifierPaiement") < callback.indexOf("marquerPaye"),
  "le callback doit interroger la passerelle avant de marquer payé",
);
check(
  callback.indexOf("marquerPaye") < callback.indexOf("enregistrerAchat"),
  "aucun achat ne doit être écrit avant la transition atomique « payé »",
);
check(
  /order\.statut\s*!==\s*"en_attente"/.test(callback),
  "le callback doit refuser les commandes qui ne sont pas en attente (sauf déjà payées)",
);

/* 3) Le téléchargement d'un livre reste réservé à son acheteur. ----------- */
const download = src("app/api/books/download/[slug]/route.ts");
check(
  /possede\(email,\s*"book",\s*slugAchat\)/.test(download),
  "le téléchargement doit exiger la possession du livre",
);
check(
  /!\s*proprietaire\s*&&\s*!admin/.test(download),
  "le téléchargement doit refuser quand ni propriétaire ni admin",
);
check(
  /Cache-Control":\s*"private, no-store"/.test(download),
  "le téléchargement ne doit jamais être mis en cache",
);

/* 4) La transition de paiement reste idempotente et fail-closed. ---------- */
const orders = src("lib/orders.ts");
check(
  /if \(order\.statut === "paye"\) return order;/.test(orders),
  "marquerPaye doit être idempotent pour une commande déjà payée",
);
check(
  /if \(order\.statut !== "en_attente"\) return null;/.test(orders),
  "marquerPaye doit refuser toute transition depuis un état non « en_attente »",
);
check(
  /if \(!order\.paymentProvider \|\| !order\.paymentRef\) return null;/.test(orders),
  "marquerPaye doit exiger la référence de passerelle persistée avant de payer",
);

/* 5) Le résolveur officiel reste fail-closed. ----------------------------- */
const files = src("lib/files.ts");
check(
  /if \(fs\.existsSync\(dossierEditorial\) && fs\.statSync\(dossierEditorial\)\.isDirectory\(\)\)/.test(files),
  "la résolution doit privilégier le dossier éditorial versionné",
);
check(
  files.indexOf("if (fs.existsSync(dossierEditorial)") < files.indexOf("const uploadsRoot"),
  "l'upload ne doit être utilisé qu'en l'absence de dossier éditorial",
);

/* 6) Les pages « échantillon » ne doivent jamais exposer le PDF complet. -- */
const samples = src("app/api/books/samples/[slug]/[fichier]/route.ts");
check(
  samples.includes("FICHIER_VALIDE") && samples.includes("page-\\d{2}\\.jpg"),
  "les échantillons n'acceptent que des images page-NN.jpg",
);
check(
  samples.includes("SLUG_VALIDE") && samples.includes("[a-z0-9-]"),
  "le slug d'échantillon est validé par liste blanche",
);
check(
  samples.indexOf("startsWith(racine") >= 0,
  "le chemin d'échantillon reste confiné sous content/livres",
);
check(
  !/cheminFichier/.test(samples),
  "les échantillons ne passent pas par le résolveur de fichiers d'achat",
);
check(
  /Content-Type": "image\/jpeg"/.test(samples),
  "les échantillons sont servis comme images (jamais comme PDF)",
);

console.log(`✔ tests-achat-guards: ${assertions} assertions passed`);
