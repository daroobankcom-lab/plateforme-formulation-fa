#!/usr/bin/env node
/**
 * tests-securite.mjs — suite de vérification de l'audit de sécurité.
 *
 * Prérequis :
 *   1. serveur lancé (npm run dev ou npm run start) ;
 *   2. variable TRUST_PROXY=1 dans le .env, afin que chaque acteur du test
 *      puisse annoncer sa propre adresse (en-tête x-forwarded-for).
 *      Sans cela, tous les appels partageraient un unique compartiment de
 *      limitation et la règle « 5 inscriptions / heure » ferait sauter les
 *      tests suivants ;
 *   3. variable DATABASE_URL pointant vers la même base que le serveur
 *      (comptes et OTP vivent dans PostgreSQL depuis la migration 2026-11).
 *
 * Usage :
 *   node scripts/tests-securite.mjs [http://127.0.0.1:3000]
 *   Dans le compose dev : docker compose exec web node scripts/tests-securite.mjs http://127.0.0.1:3000
 *
 * Sortie : ✔ / ✘ par test ; code de sortie 1 si un test échoue (compatible CI).
 * Les tests créent des comptes de démonstration dans PostgreSQL et les nettoient.
 */
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import pgModule from "pg";

const { Client } = pgModule;

/** Client PostgreSQL paresseux — même base que le serveur testé. */
let clientPg = null;
async function bdd() {
  if (!clientPg) {
    if (!process.env.DATABASE_URL) {
      throw new Error("DATABASE_URL n'est pas défini — les comptes/OTP de test vivent dans PostgreSQL (voir l'en-tête de ce script).");
    }
    clientPg = new Client({ connectionString: process.env.DATABASE_URL });
    await clientPg.connect();
  }
  return clientPg;
}

const BASE = process.argv[2] || process.env.BASE_URL || "http://127.0.0.1:3000";
const MOT_DE_PASSE = "Motdepasse123!";

const resultats = [];
const comptesCrees = [];

/* ---------------------------- client HTTP minimal ---------------------------- */

function requete(chemin, options = {}) {
  return new Promise((resoudre, rejeter) => {
    const url = new URL(chemin, BASE);
    const entetes = { ...(options.headers || {}) };
    let corps = options.body;
    if (corps && typeof corps === "object" && !(corps instanceof Buffer)) {
      corps = JSON.stringify(corps);
      entetes["Content-Type"] = "application/json";
    }
    if (corps) entetes["Content-Length"] = Buffer.byteLength(corps);

    const req = http.request(
      url,
      { method: options.method || "GET", headers: entetes, timeout: 30000 },
      (res) => {
        const morceaux = [];
        res.on("data", (d) => morceaux.push(d));
        res.on("end", () => {
          const texte = Buffer.concat(morceaux).toString("utf8");
          resoudre({
            statut: res.statusCode,
            entetes: res.headers,
            texte,
            json: () => {
              try {
                return JSON.parse(texte);
              } catch {
                return null;
              }
            },
          });
        });
      },
    );
    req.on("error", rejeter);
    req.on("timeout", () => req.destroy(new Error("timeout")));
    if (corps) req.write(corps);
    req.end();
  });
}

function cookieDe(res, nom) {
  const brut = res.entetes["set-cookie"] || [];
  for (const c of brut) if (c.startsWith(nom + "=")) return c.split(";")[0];
  return null;
}

/* ------------------------- acteurs : une IP chacun ------------------------- */

const RESEAUX_TEST = ["192.0.2", "198.51.100", "203.0.113"]; // plages réservées aux tests (RFC 5737)
const ipsDejaUtilisees = new Set();

/**
 * Adresse IP unique par acteur, pour isoler les compteurs de limitation.
 * Tirage aléatoire : une exécution précédente ayant bloqué une adresse
 * (verrouillage de 15 min) ne doit pas fausser la suivante.
 */
function ipUnique() {
  for (let essai = 0; essai < 200; essai++) {
    const reseau = RESEAUX_TEST[Math.floor(Math.random() * RESEAUX_TEST.length)];
    const ip = `${reseau}.${1 + Math.floor(Math.random() * 254)}`;
    if (!ipsDejaUtilisees.has(ip)) {
      ipsDejaUtilisees.add(ip);
      return ip;
    }
  }
  return `203.0.113.${Date.now() % 254 + 1}`;
}

let compteurEmail = 0;
function emailUnique() {
  compteurEmail += 1;
  return `secu${Date.now()}_${compteurEmail}@test.local`;
}

let compteurTel = 0;
const telephonesOtpTest = [];
/** Numéro de mobile iranien valide, unique par exécution. */
function telUnique() {
  compteurTel += 1;
  return "0912" + String(Date.now()).slice(-5) + String(compteurTel).padStart(2, "0");
}

/**
 * Crée un compte utilisateur avec sa propre adresse IP.
 *
 * L'API d'inscription par mot de passe (/api/auth/register) a été retirée :
 * l'inscription publique passe désormais exclusivement par l'OTP. Le compte
 * de test est donc écrit directement dans la table `comptes` (même format
 * scrypt$sel$empreinte que lib/auth.ts — cf. scripts/creer-utilisateur-test.mjs)
 * puis la session est ouverte via /api/auth/login, la voie conservée pour
 * les comptes anciens.
 */
async function creerCompte(nom) {
  const email = emailUnique();
  const ip = ipUnique();
  const sel = crypto.randomBytes(16);
  const empreinte = crypto.scryptSync(MOT_DE_PASSE.normalize("NFKC"), sel, 64);
  const hache = `scrypt$${sel.toString("hex")}$${empreinte.toString("hex")}`;
  const nouveauCompte = {
    id: "usr_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
    name: nom,
    email,
    password: hache,
    role: "student",
    createdAt: new Date().toISOString(),
  };
  const b = await bdd();
  await b.query(
    "INSERT INTO comptes (email, telephone, doc) VALUES ($1, NULL, $2) ON CONFLICT (email) DO NOTHING",
    [email, nouveauCompte],
  );
  const r = await requete("/api/auth/login", {
    method: "POST",
    body: { email, password: MOT_DE_PASSE },
    headers: { "x-forwarded-for": ip },
  });
  if (r.statut !== 200) {
    throw new Error(`connexion du compte de test « ${nom} » refusée (${r.statut}) : ${r.texte.slice(0, 140)}`);
  }
  const compte = { nom, email, ip, auth: cookieDe(r, "auth_token") };
  comptesCrees.push(compte);
  return compte;
}

/** Achète un livre et renvoie la référence de commande. */
async function commander(compte, slug) {
  const panier = await requete("/api/cart", {
    method: "POST",
    body: { type: "book", slug },
    headers: { Cookie: compte.auth, "x-forwarded-for": compte.ip },
  });
  const cartId = cookieDe(panier, "cart_id");
  const cmd = await requete("/api/checkout", {
    method: "POST",
    headers: { Cookie: [compte.auth, cartId].filter(Boolean).join("; "), "x-forwarded-for": compte.ip },
  });
  if (cmd.statut !== 200) throw new Error("commande refusée : " + cmd.texte.slice(0, 140));
  return cmd.json().redirect.split("/").pop();
}

/* --------------------------------- assertions --------------------------------- */

async function test(nom, fn) {
  try {
    const detail = await fn();
    const ignore = typeof detail === "string" && detail.startsWith("IGNORÉ");
    resultats.push({ nom, ok: true, ignore, detail });
    console.log(`  ${ignore ? "○" : "✔"} ${nom}${detail ? "  — " + detail : ""}`);
  } catch (e) {
    resultats.push({ nom, ok: false, detail: e.message });
    console.log(`  ✘ ${nom}  — ${e.message}`);
  }
}

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

/* ================================= LES TESTS ================================= */

console.log(`\n=== Suite de sécurité — ${BASE} ===\n`);

/* -------------------------------------------------------------------------- */
console.log("[1] En-têtes de protection");

await test("Content-Security-Policy présente", async () => {
  const r = await requete("/");
  assert(r.entetes["content-security-policy"], "CSP absente");
  const csp = r.entetes["content-security-policy"];
  assert(csp.includes("object-src 'none'"), "object-src 'none' manquant");
  assert(csp.includes("frame-ancestors 'none'"), "frame-ancestors manquant");
  return "default-src 'self'";
});

await test("X-Content-Type-Options: nosniff", async () => {
  const r = await requete("/");
  assert(r.entetes["x-content-type-options"] === "nosniff", "en-tête absent ou incorrect");
  return "nosniff";
});

await test("Referrer-Policy (nom d'en-tête standard)", async () => {
  const r = await requete("/");
  assert(r.entetes["referrer-policy"], "en-tête absent (vérifier la casse du nom)");
  return r.entetes["referrer-policy"];
});

await test("X-Frame-Options", async () => {
  const r = await requete("/");
  assert(r.entetes["x-frame-options"], "X-Frame-Options absent");
  return r.entetes["x-frame-options"];
});

await test("Permissions-Policy restrictive", async () => {
  const r = await requete("/");
  assert(r.entetes["permissions-policy"], "en-tête absent");
  return r.entetes["permissions-policy"];
});

await test("X-Powered-By masqué", async () => {
  const r = await requete("/");
  assert(!r.entetes["x-powered-by"], "X-Powered-By encore exposé");
  return "absent";
});

await test("HSTS cohérent avec le protocole utilisé", async () => {
  const r = await requete("/");
  const hsts = r.entetes["strict-transport-security"];
  if (BASE.startsWith("https://")) assert(hsts, "HSTS attendu en HTTPS");
  else assert(!hsts, "HSTS ne doit pas être envoyé en http:// (bloquerait le dev local)");
  return BASE.startsWith("https://") ? "activé" : "désactivé en local (correct)";
});

/* -------------------------------------------------------------------------- */
console.log("\n[2] Authentification — anti force brute");

await test("Verrouillage après 8 échecs de connexion", async () => {
  const ip = ipUnique();
  const cible = emailUnique(); // cible neuve à chaque exécution : état propre
  let dernier = null;
  let nb401 = 0;
  for (let i = 0; i < 10; i++) {
    dernier = await requete("/api/auth/login", {
      method: "POST",
      body: { email: cible, password: "MotDePasseFaux123" },
      headers: { "x-forwarded-for": ip },
    });
    if (dernier.statut === 401) nb401 += 1;
    if (dernier.statut === 429) break;
  }
  assert(nb401 <= 8, `${nb401} échecs acceptés avant blocage (attendu ≤ 8)`);
  assert(dernier.statut === 429, `attendu 429, obtenu ${dernier.statut}`);
  assert(dernier.entetes["retry-after"], "en-tête Retry-After absent");
  return `bloqué après ${nb401} essais, Retry-After ${dernier.entetes["retry-after"]}s`;
});

await test("Limitation par compte : l'IP seule ne suffit pas à contourner", async () => {
  const email = emailUnique(); // cible neuve : état propre
  const resultatsLocaux = [];
  for (let i = 0; i < 10; i++) {
    const r = await requete("/api/auth/login", {
      method: "POST",
      body: { email, password: "MotDePasseFaux123" },
      // À chaque essai une IP DIFFÉRENTE : seul le compteur « par compte »
      // peut arrêter l'attaque.
      headers: { "x-forwarded-for": ipUnique() },
    });
    resultatsLocaux.push(r.statut);
    if (r.statut === 429) break;
  }
  assert(
    resultatsLocaux.includes(429),
    "10 IP différentes n'ont pas été bloquées : " + resultatsLocaux.join(","),
  );
  return `bloqué malgré le changement d'IP (${resultatsLocaux.filter((s) => s === 401).length} essais)`;
});

await test("Message d'erreur identique quel que soit le compte", async () => {
  const a = await requete("/api/auth/login", {
    method: "POST",
    body: { email: "inconnu-aaa@test.local", password: "aaa" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  const b = await requete("/api/auth/login", {
    method: "POST",
    body: { email: "inconnu-bbb@test.local", password: "bbb" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(a.statut === 401 && b.statut === 401, `statuts inattendus ${a.statut}/${b.statut}`);
  assert(a.json()?.error === b.json()?.error, "messages différents : fuite d'information");
  return "messages identiques";
});

await test("Le jeton de session reste dans un cookie HttpOnly", async () => {
  const c = await creerCompte("Cookie");
  const r = await requete("/api/auth/login", {
    method: "POST",
    body: { email: c.email, password: MOT_DE_PASSE },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 200, "connexion refusée : " + r.texte.slice(0, 120));
  assert(!r.texte.includes('"token"'), "le jeton apparaît dans le corps de la réponse");
  const brut = (r.entetes["set-cookie"] || []).join(";");
  assert(/auth_token=/.test(brut), "cookie auth_token absent");
  assert(/HttpOnly/i.test(brut), "le cookie n'est pas HttpOnly");
  return "HttpOnly, absent du JSON";
});

/* -------------------------------------------------------------------------- */
console.log("\n[3] Parcours unique OTP — inscription et connexion fusionnées");

await test("L'API d'inscription par mot de passe est retirée (404)", async () => {
  const r = await requete("/api/auth/register", {
    method: "POST",
    body: { name: "t", email: emailUnique(), password: MOT_DE_PASSE },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 404, `attendu 404, obtenu ${r.statut}`);
  return "404 — création de compte uniquement via OTP";
});

await test("/register redirige définitivement vers /login (308)", async () => {
  const r = await requete("/register", { headers: { "x-forwarded-for": ipUnique() } });
  assert(r.statut === 308, `attendu 308, obtenu ${r.statut}`);
  const loc = String(r.entetes["location"] || "");
  assert(loc.endsWith("/login"), "destination inattendue : " + loc);
  return "308 → /login";
});

await test("OTP : numéro de mobile invalide rejeté", async () => {
  const r = await requete("/api/otp/send", {
    method: "POST",
    body: { telephone: "12345", but: "login" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 400, `attendu 400, obtenu ${r.statut}`);
  return "400";
});

await test("OTP : « but » invalide rejeté", async () => {
  const r = await requete("/api/otp/send", {
    method: "POST",
    body: { telephone: "09123456789", but: "autre" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 400, `attendu 400, obtenu ${r.statut}`);
  return "400";
});

await test("OTP : code manquant ou mal formé rejeté", async () => {
  const r = await requete("/api/auth/otp", {
    method: "POST",
    body: { telephone: "09123456789", code: "" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 400, `attendu 400, obtenu ${r.statut}`);
  return "400";
});

await test("OTP : code à 6 chiffres refusé (format à 5 chiffres)", async () => {
  const r = await requete("/api/auth/otp", {
    method: "POST",
    body: { telephone: "09123456789", code: "123456" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 400, `attendu 400, obtenu ${r.statut}`);
  assert((r.json()?.error || "").includes("۵ رقم"), "message inattendu : " + r.texte.slice(0, 90));
  return "400 — «کد تأیید باید ۵ رقم باشد»";
});

await test("OTP : code expiré refusé (validité 10 minutes)", async () => {
  // Entrée périmée écrite directement dans le dépôt de codes : la
  // vérification doit la rejeter (et la purger) avant même de comparer
  // l'empreinte — c'est la logique d'expiration des 10 minutes.
  const tel = telUnique();
  telephonesOtpTest.push(tel);
  const expireLe = Date.now() - 1000;
  const envoyeLe = Date.now() - 601_000;
  const b = await bdd();
  await b.query(
    "INSERT INTO otp_codes (cle, expire_le, envoye_le, tentatives, doc) VALUES ($1, $2, $3, 0, $4) " +
      "ON CONFLICT (cle) DO UPDATE SET expire_le = $2, envoye_le = $3, tentatives = 0, doc = $4",
    [
      `login:${tel}`,
      expireLe,
      envoyeLe,
      { telephone: tel, but: "login", empreinte: "essai", expireLe, envoyeLe, tentatives: 0 },
    ],
  );
  const r = await requete("/api/auth/otp", {
    method: "POST",
    body: { telephone: tel, code: "12345" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 400, `attendu 400, obtenu ${r.statut}`);
  assert((r.json()?.error || "").includes("منقضی"), "message inattendu : " + r.texte.slice(0, 90));
  return "400 — «منقضی شده»";
});

await test("OTP : deux demandes rapprochées bloquées (espacement 90 s)", async () => {
  const tel = telUnique();
  telephonesOtpTest.push(tel);
  const r1 = await requete("/api/otp/send", {
    method: "POST",
    body: { telephone: tel, but: "login" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r1.statut === 200, `premier envoi refusé (${r1.statut}) : ` + r1.texte.slice(0, 100));
  assert(r1.json()?.expireEnS === 600, "validité attendue : 600 s (10 minutes)");
  const r2 = await requete("/api/otp/send", {
    method: "POST",
    body: { telephone: tel, but: "login" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r2.statut === 429, `attendu 429, obtenu ${r2.statut}`);
  return "200 (code valable 600 s) puis 429";
});

await test("OTP : plafond de 2 codes / 3 minutes — message clair + Retry-After", async () => {
  // Deux envois réussis simulés dans la fenêtre de 3 minutes (écrits
  // directement dans l'historique) : la troisième demande doit être
  // bloquée avec le message de dépassement de limite.
  const tel = telUnique();
  telephonesOtpTest.push(tel);
  const maintenant = Date.now();
  const b = await bdd();
  await b.query(
    "INSERT INTO otp_envois (telephone, instants) VALUES ($1, ARRAY[$2, $3]::bigint[]) " +
      "ON CONFLICT (telephone) DO UPDATE SET instants = ARRAY[$2, $3]::bigint[]",
    [tel, maintenant - 5000, maintenant - 2000],
  );
  const r = await requete("/api/otp/send", {
    method: "POST",
    body: { telephone: tel, but: "login" },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 429, `attendu 429, obtenu ${r.statut}`);
  assert((r.json()?.error || "").includes("حد مجاز"), "message inattendu : " + r.texte.slice(0, 120));
  assert(Number(r.entetes["retry-after"]) >= 1, "Retry-After absent ou nul");
  return "429 — «از حد مجاز گذشته‌اید» + Retry-After";
});

/* -------------------------------------------------------------------------- */
console.log("\n[4] Contrôle d'accès et cloisonnement des données");

const acheteur = await creerCompte("Acheteur");
const refA = await commander(acheteur, "aloe-vera-fa");
console.log(`     (jeu d'essai : compte ${acheteur.email}, commande ${refA})`);

await test("Référence de commande non énumérable", async () => {
  assert(/^ORD-\d{4}-\d{5}-[0-9A-F]{4}$/.test(refA), "format inattendu : " + refA);
  return refA;
});

await test("Commande lisible par son propriétaire", async () => {
  const r = await requete(`/api/orders/${refA}`, {
    headers: { Cookie: acheteur.auth, "x-forwarded-for": acheteur.ip },
  });
  assert(r.statut === 200, `attendu 200, obtenu ${r.statut}`);
  return "200";
});

await test("Commande d'un AUTRE utilisateur invisible (404)", async () => {
  const autre = await creerCompte("Curieux");
  const r = await requete(`/api/orders/${refA}`, {
    headers: { Cookie: autre.auth, "x-forwarded-for": autre.ip },
  });
  assert(r.statut === 404, `attendu 404, obtenu ${r.statut} — fuite de données !`);
  return "404 (aucune fuite d'existence)";
});

await test("Commande inaccessible sans session", async () => {
  const r = await requete(`/api/orders/${refA}`, { headers: { "x-forwarded-for": ipUnique() } });
  assert(r.statut === 401, `attendu 401, obtenu ${r.statut}`);
  return "401";
});

await test("Callback de paiement refusé sans authentification", async () => {
  const r = await requete(`/api/payment/callback?ref=${refA}`, {
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert([302, 307].includes(r.statut), `attendu une redirection, obtenu ${r.statut}`);
  const loc = r.entetes.location || "";
  assert(loc.includes("/checkout/failure"), "devrait échouer, obtenu : " + loc);
  return "redirigé vers /checkout/failure";
});

await test("Callback de paiement refusé même pour une commande d'autrui", async () => {
  const autre = await creerCompte("Intrus");
  const r = await requete(`/api/payment/callback?ref=${refA}`, {
    headers: { Cookie: autre.auth, "x-forwarded-for": autre.ip },
  });
  assert([302, 307].includes(r.statut), `attendu une redirection, obtenu ${r.statut}`);
  const loc = decodeURIComponent(r.entetes.location || "");
  assert(!loc.includes("/checkout/success"), "a validé la commande d'un autre !");
  return "refusé";
});

await test("Téléchargement d'un livre NON acheté interdit (403)", async () => {
  const r = await requete("/api/books/download/hyaluronic-fa", {
    headers: { Cookie: acheteur.auth, "x-forwarded-for": acheteur.ip },
  });
  assert(r.statut === 403, `attendu 403, obtenu ${r.statut}`);
  return "403";
});

await test("Téléchargement d'un livre acheté autorisé", async () => {
  const r = await requete("/api/books/download/aloe-vera-fa", {
    headers: { Cookie: acheteur.auth, "x-forwarded-for": acheteur.ip },
  });
  assert(r.statut === 200, `attendu 200, obtenu ${r.statut}`);
  assert(r.entetes["x-content-type-options"] === "nosniff", "nosniff absent");
  const ko = Number(r.entetes["content-length"] || 0) / 1024;
  return `${ko.toFixed(0)} Ko, ${r.entetes["content-type"]}`;
});

await test("Téléchargement sans session refusé", async () => {
  const r = await requete("/api/books/download/aloe-vera-fa", {
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 403, `attendu 403, obtenu ${r.statut}`);
  return "403";
});

await test("/admin inaccessible sans session admin", async () => {
  const r = await requete("/admin", { headers: { Cookie: acheteur.auth } });
  assert(r.statut === 404, `attendu 404 (URL de connexion discrète), obtenu ${r.statut}`);
  return "404";
});

await test("/admin/login n'existe plus (URL retirée)", async () => {
  const r = await requete("/admin/login", { headers: { "x-forwarded-for": ipUnique() } });
  assert(r.statut === 404, `attendu 404, obtenu ${r.statut}`);
  return "404";
});

/* -------------------------------------------------------------------------- */
console.log("\n[5] Validation des entrées");

await test("Traversée de répertoire sur /api/covers bloquée (400)", async () => {
  for (const p of ["..%2F..%2Fpackage.json", "%2e%2e%2f%2e%2e%2fetc%2fpasswd", "MAJUSCULES"]) {
    const r = await requete("/api/covers/" + p, { headers: { "x-forwarded-for": ipUnique() } });
    assert(r.statut === 400, `"${p}" a renvoyé ${r.statut} au lieu de 400`);
  }
  return "3 tentatives bloquées";
});

await test("Couverture valide toujours servie", async () => {
  const r = await requete("/api/covers/aloe-vera-fa", { headers: { "x-forwarded-for": ipUnique() } });
  assert(r.statut === 200, `attendu 200, obtenu ${r.statut}`);
  return "200 " + r.entetes["content-type"];
});

await test("Corps de requête surdimensionné refusé (413)", async () => {
  const r = await requete("/api/cart", {
    method: "POST",
    body: { type: "book", slug: "aloe-vera-fa", bourrage: "x".repeat(200000) },
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 413, `attendu 413, obtenu ${r.statut}`);
  return "413";
});

await test("JSON-LD : échappement anti-XSS (skill dompurify)", async () => {
  // Le JSON-LD est injecté tel quel dans un <script>. Si un titre contenait
  // « </script> », la balise serait fermée prématurément : XSS persistante.
  // On vérifie sur les pages réellement servies que le bloc ne contient
  // aucun « < » littéral et qu'il reste un JSON valide.
  const pages = ["/", "/blog/why-cream-separates", "/books/aloe-vera-in-cosmetics", "/books", "/video-cosmetic-formulation-courses", "/blog"];
  let verifiees = 0;

  for (const chemin of pages) {
    const r = await requete(chemin, { headers: { "x-forwarded-for": ipUnique() } });
    assert(r.statut === 200, `${chemin} a renvoyé ${r.statut}`);

    const blocs = [
      ...r.texte.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/gs),
    ].map((m) => m[1]);
    assert(blocs.length > 0, `${chemin} : aucun bloc JSON-LD`);

    for (const bloc of blocs) {
      assert(!bloc.includes("<"), `${chemin} : caractère « < » non échappé dans le JSON-LD`);
      assert(!bloc.includes(">"), `${chemin} : caractère « > » non échappé dans le JSON-LD`);
      let objet;
      try {
        objet = JSON.parse(bloc);
      } catch (e) {
        throw new Error(`${chemin} : JSON-LD invalide — ${e.message}`);
      }
      assert(objet && typeof objet === "object", `${chemin} : JSON-LD non objet`);
    }
    verifiees += blocs.length;
  }
  return `${pages.length} pages, ${verifiees} bloc(s) JSON-LD valides et échappés`;
});

await test("JSON invalide refusé (400)", async () => {
  const r = await requete("/api/cart", {
    method: "POST",
    headers: { "Content-Type": "application/json", "x-forwarded-for": ipUnique() },
    body: "{ ceci n'est pas du json",
  });
  assert(r.statut === 400, `attendu 400, obtenu ${r.statut}`);
  return "400";
});

/* -------------------------------------------------------------------------- */
console.log("\n[6] Intégrité des données");

await test("L'ancienne API d'achat direct est désactivée sans créer de droits", async () => {
  const c = await creerCompte("AchatDirectBloque");
  const reponses = await Promise.all(
    Array.from({ length: 8 }, () =>
      requete("/api/purchase", {
        method: "POST",
        body: { type: "book", slug: "vitamine-c-fa" },
        headers: { Cookie: c.auth, "x-forwarded-for": c.ip },
      }),
    ),
  );
  assert(reponses.every((r) => r.statut === 410), "l'ancienne API doit répondre 410 pour chaque requête");
  const b = await bdd();
  const compte = await b.query(
    "SELECT COUNT(*)::int AS n FROM achats WHERE email = $1 AND type = 'book' AND slug = 'vitamine-c-fa' AND statut = 'paye'",
    [c.email],
  );
  assert(Number(compte.rows[0]?.n || 0) === 0, "une requête directe a quand même créé un achat payé");
  return "8/8 requêtes refusées (410), aucun droit de téléchargement créé";
});

await test("Déconnexion : le jeton volé est révoqué côté serveur", async () => {
  const c = await creerCompte("Revoke");
  const avant = await requete("/api/auth/me", {
    headers: { Cookie: c.auth, "x-forwarded-for": c.ip },
  });
  await requete("/api/auth/logout", {
    method: "POST",
    headers: { Cookie: c.auth, "x-forwarded-for": c.ip },
  });
  // On rejoue exactement le même jeton : il doit être refusé.
  const apres = await requete("/api/auth/me", {
    headers: { Cookie: c.auth, "x-forwarded-for": c.ip },
  });
  assert(avant.statut === 200, "session absente avant le test");
  assert(apres.statut === 401, `jeton encore utilisable après déconnexion (${apres.statut})`);
  return "200 → 401";
});

await test("Aucun fichier temporaire .tmp laissé dans data/", async () => {
  const residus = fs
    .readdirSync(path.join(process.cwd(), "data"))
    .filter((f) => f.includes(".tmp"));
  assert(residus.length === 0, "résidus : " + residus.join(", "));
  return "aucun (écriture atomique confirmée)";
});

/* -------------------------------------------------------------------------- */
console.log("\n[7] Disponibilité");

await test("Toutes les pages publiques répondent 200", async () => {
  const pages = [
    "/", "/video-cosmetic-formulation-courses", "/books", "/blog", "/faq", "/about", "/contact",
    "/login", "/cart", "/account",
    "/in-person-cosmetic-formulation-workshops",
    "/online-cosmetic-formulation-courses", "/terms", "/privacy", "/sitemap.xml", "/robots.txt",
  ];
  const mauvaises = [];
  for (const p of pages) {
    const r = await requete(p, { headers: { "x-forwarded-for": ipUnique() } });
    if (r.statut !== 200) mauvaises.push(`${p}=${r.statut}`);
  }
  assert(mauvaises.length === 0, "en échec : " + mauvaises.join(", "));
  return `${pages.length} pages OK`;
});

await test("Page 404 personnalisée", async () => {
  const r = await requete("/cette-page-nexiste-pas-" + Date.now(), {
    headers: { "x-forwarded-for": ipUnique() },
  });
  assert(r.statut === 404, `attendu 404, obtenu ${r.statut}`);
  return "404";
});

await test("robots.txt exclut l'administration", async () => {
  const r = await requete("/robots.txt", { headers: { "x-forwarded-for": ipUnique() } });
  assert(r.texte.includes("Disallow: /admin"), "/admin n'est pas exclu");
  return "/admin exclu";
});

/* -------------------------------------------------------------------------- */
console.log("\n[8] Nettoyage");
await test("Suppression des comptes de test créés", async () => {
  if (!comptesCrees.length) return "aucun compte de test";
  const b = await bdd();
  const emails = comptesCrees.map((c) => c.email);
  // Achats/commandes de test d'abord (clé étrangère logique : email).
  await b.query("DELETE FROM achats WHERE email = ANY($1::text[])", [emails]);
  await b.query("DELETE FROM commandes WHERE email = ANY($1::text[])", [emails]);
  await b.query("DELETE FROM progres WHERE cle = ANY($1::text[])", [emails]);
  const r = await b.query("DELETE FROM comptes WHERE email = ANY($1::text[])", [emails]);
  return `${r.rowCount} compte(s) de test supprimé(s)`;
});

await test("Purge des données OTP de test (codes et historique d'envois)", async () => {
  if (!telephonesOtpTest.length) return "aucun numéro de test";
  const b = await bdd();
  let supprimes = 0;
  // Codes en attente : les numéros de test (l'entrée périmée est déjà
  // supprimée par la vérification elle-même).
  const r1 = await b.query(
    "DELETE FROM otp_codes WHERE cle = ANY($1::text[])",
    [telephonesOtpTest.map((t) => `login:${t}`)],
  );
  supprimes += r1.rowCount;
  // Historique des envois (plafond 2 / 3 min) + numéros vérifiés.
  const r2 = await b.query("DELETE FROM otp_envois WHERE telephone = ANY($1::text[])", [telephonesOtpTest]);
  const r3 = await b.query("DELETE FROM telephones_verifies WHERE telephone = ANY($1::text[])", [telephonesOtpTest]);
  supprimes += r2.rowCount + r3.rowCount;
  return `${telephonesOtpTest.length} numéro(s) traité(s), ${supprimes} entrée(s) supprimée(s)`;
});

// Fermeture explicite de la connexion PostgreSQL : sans cela, le socket
// ouvert maintient la boucle d'événements vivante et le script ne rend
// jamais la main (CI qui « pend » sans raison apparente).

/* ================================== BILAN ================================== */

const echecs = resultats.filter((r) => !r.ok);
const ignores = resultats.filter((r) => r.ignore);
console.log("\n" + "=".repeat(66));
console.log(
  `BILAN : ${resultats.length - echecs.length - ignores.length}/${resultats.length - ignores.length} tests exécutés avec succès` +
    (ignores.length ? ` (${ignores.length} ignorés)` : ""),
);
console.log("=".repeat(66));
if (clientPg) {
  try { await clientPg.end(); } catch {}
}
if (echecs.length) {
  console.log("\nÉchecs :");
  for (const e of echecs) console.log("  ✘ " + e.nom + " — " + e.detail);
  process.exit(1);
}
console.log("\nTous les tests de sécurité sont passés.\n");
