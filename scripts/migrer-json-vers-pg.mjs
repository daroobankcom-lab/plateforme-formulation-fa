#!/usr/bin/env node
// scripts/migrer-json-vers-pg.mjs — migration UNIQUE data/*.json → PostgreSQL.
//
// Contexte : la plateforme est passée de fichiers JSON à PostgreSQL (2026-11).
// Les données déjà enregistrées (comptes, commandes, achats, paniers,
// messages, progression, numéros vérifiés, jetons révoqués) vivent encore
// dans data/*.json sur le serveur de production : ce script les copie dans
// la base. Il est IDEMPOTENT : relancer ne duplique rien (ON CONFLICT DO
// NOTHING partout) et ne supprime JAMAIS rien.
//
// ⚠️ Le DDL ci-dessous est une copie exacte de lib/db.ts — si le schéma
//    évolue, mettre les deux à jour ensemble (outil à usage unique).
//
// Exécution (production, après le déploiement de la version PostgreSQL) :
//   docker exec zibology-production node scripts/migrer-json-vers-pg.mjs
// Dev (compose) :
//   docker compose exec web node scripts/migrer-json-vers-pg.mjs
//
// Avant de lancer : une sauvegarde de data/ et un pg_dump récents.

import fs from "node:fs";
import path from "node:path";
import pgModule from "pg";

const { Client } = pgModule;

/* -------------------------- DDL (copie de lib/db.ts) ------------------------- */

const DDL = `
CREATE TABLE IF NOT EXISTS comptes (
  email      text PRIMARY KEY,
  telephone  text,
  doc        jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS comptes_telephone ON comptes (telephone);

CREATE TABLE IF NOT EXISTS commandes (
  ref   text PRIMARY KEY,
  email text NOT NULL,
  doc   jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS commandes_email ON commandes (email);

CREATE TABLE IF NOT EXISTS compteurs (
  annee  integer PRIMARY KEY,
  numero bigint NOT NULL
);

CREATE TABLE IF NOT EXISTS paniers (
  id  text PRIMARY KEY,
  doc jsonb NOT NULL
);

CREATE TABLE IF NOT EXISTS achats (
  id     text PRIMARY KEY,
  email  text NOT NULL,
  type   text NOT NULL,
  slug   text NOT NULL,
  statut text NOT NULL,
  doc    jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS achats_email ON achats (email);
CREATE UNIQUE INDEX IF NOT EXISTS achats_uniques_payes
  ON achats (email, type, slug) WHERE statut = 'paye';

CREATE TABLE IF NOT EXISTS messages (
  id  text PRIMARY KEY,
  doc jsonb NOT NULL
);

CREATE TABLE IF NOT EXISTS otp_codes (
  cle        text PRIMARY KEY,
  expire_le  bigint NOT NULL,
  envoye_le  bigint NOT NULL,
  tentatives integer NOT NULL DEFAULT 0,
  doc        jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS otp_codes_expire ON otp_codes (expire_le);

CREATE TABLE IF NOT EXISTS otp_envois (
  telephone text PRIMARY KEY,
  instants  bigint[] NOT NULL DEFAULT ARRAY[]::bigint[]
);

CREATE TABLE IF NOT EXISTS telephones_verifies (
  telephone text PRIMARY KEY,
  doc       jsonb NOT NULL
);

CREATE TABLE IF NOT EXISTS progres (
  cle text PRIMARY KEY,
  doc jsonb NOT NULL
);

CREATE TABLE IF NOT EXISTS jetons_revoques (
  jti text PRIMARY KEY,
  exp bigint NOT NULL
);

CREATE TABLE IF NOT EXISTS demandes_gratuites (
  id        text PRIMARY KEY,
  telephone text NOT NULL,
  ressource text NOT NULL,
  instant   bigint NOT NULL,
  doc       jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS demandes_telephone ON demandes_gratuites (telephone);

/* ---------- ایمیل‌های ارسالی از پنل مدیریت (2026-11) — آینهٔ lib/db.ts ---------- */
CREATE TABLE IF NOT EXISTS emails_envoyes (
  id        text PRIMARY KEY,
  instant   bigint NOT NULL,
  destinataire text NOT NULL,
  sujet     text NOT NULL,
  doc       jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS emails_envoyes_instant ON emails_envoyes (instant);
`;

/* --------------------------------- utilitaires -------------------------------- */

function lireJson(nom, defaut) {
  const p = path.join(process.cwd(), "data", nom);
  if (!fs.existsSync(p)) return defaut;
  try {
    const brut = fs.readFileSync(p, "utf8").replace(/^\uFEFF/, "").trim();
    return brut ? JSON.parse(brut) : defaut;
  } catch (e) {
    console.error(`  ✘ ${nom} illisible : ${e.message}`);
    return defaut;
  }
}

const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/;

async function main() {
  if (!process.env.DATABASE_URL) {
    console.error("✘ DATABASE_URL n'est pas défini — lancez le script DANS le conteneur web :");
    console.error("    docker exec zibology-production node scripts/migrer-json-vers-pg.mjs");
    process.exit(1);
  }

  console.log("=== Migration data/*.json → PostgreSQL ===\n");
  const c = new Client({ connectionString: process.env.DATABASE_URL });
  await c.connect();

  // 0) Schéma (idempotent).
  await c.query(DDL);
  console.log("  ✔ tables présentes (CREATE IF NOT EXISTS)");

  let total = 0;

  // 1) Comptes — users.json : Compte[]
  {
    const liste = lireJson("users.json", []).filter(
      (u) => u && typeof u.email === "string" && EMAIL_RE.test(u.email),
    );
    let n = 0;
    for (const u of liste) {
      const email = u.email.trim().toLowerCase();
      const r = await c.query(
        "INSERT INTO comptes (email, telephone, doc) VALUES ($1, $2, $3) ON CONFLICT (email) DO NOTHING",
        [email, u.telephone || null, { ...u, email }],
      );
      n += r.rowCount;
    }
    console.log(`  comptes          : ${liste.length} lus, ${n} insérés`);
    total += n;
  }

  // 2) Commandes — orders.json : Order[]  (+ compteurs par année)
  {
    const liste = lireJson("orders.json", []).filter((o) => o && typeof o.ref === "string");
    let n = 0;
    for (const o of liste) {
      const r = await c.query(
        "INSERT INTO commandes (ref, email, doc) VALUES ($1, $2, $3) ON CONFLICT (ref) DO NOTHING",
        [o.ref, String(o.email || "").trim().toLowerCase(), o],
      );
      n += r.rowCount;
    }
    // Compteur annuel = plus grand numéro déjà attribué (pour ne jamais
    // réémettre une référence existante).
    const maxParAnnee = {};
    for (const o of liste) {
      const m = /^ORD-(\d{4})-(\d+)/.exec(o.ref || "");
      if (!m) continue;
      const annee = Number(m[1]);
      const numero = Number(m[2]);
      if (numero > (maxParAnnee[annee] || 0)) maxParAnnee[annee] = numero;
    }
    for (const [annee, numero] of Object.entries(maxParAnnee)) {
      await c.query(
        "INSERT INTO compteurs (annee, numero) VALUES ($1, $2) " +
          "ON CONFLICT (annee) DO UPDATE SET numero = GREATEST(compteurs.numero, $2)",
        [Number(annee), numero],
      );
    }
    console.log(
      `  commandes        : ${liste.length} lus, ${n} insérés, compteurs mis à jour (${JSON.stringify(maxParAnnee)})`,
    );
    total += n;
  }

  // 3) Achats — purchases.json : Achat[]
  {
    const liste = lireJson("purchases.json", []).filter((a) => a && typeof a.id === "string");
    let n = 0;
    for (const a of liste) {
      const r = await c.query(
        "INSERT INTO achats (id, email, type, slug, statut, doc) VALUES ($1, $2, $3, $4, $5, $6) " +
          "ON CONFLICT (id) DO NOTHING",
        [a.id, String(a.email || "").trim().toLowerCase(), String(a.type || ""), String(a.slug || ""), String(a.statut || "paye"), a],
      );
      n += r.rowCount;
    }
    console.log(`  achats           : ${liste.length} lus, ${n} insérés`);
    total += n;
  }

  // 4) Paniers — carts.json : Record<id non signé, Cart>
  {
    const tous = lireJson("carts.json", {});
    const entrees = Object.entries(tous).filter(([, v]) => v && Array.isArray(v.items));
    let n = 0;
    for (const [id, cart] of entrees) {
      const r = await c.query("INSERT INTO paniers (id, doc) VALUES ($1, $2) ON CONFLICT (id) DO NOTHING", [
        id.split(".")[0], // clé = id non signé (comme lib/cart.ts)
        cart,
      ]);
      n += r.rowCount;
    }
    console.log(`  paniers          : ${entrees.length} lus, ${n} insérés`);
    total += n;
  }

  // 5) Messages — messages.json : MessageContact[]
  {
    const liste = lireJson("messages.json", []).filter((m) => m && typeof m.id === "string");
    let n = 0;
    for (const m of liste) {
      const r = await c.query("INSERT INTO messages (id, doc) VALUES ($1, $2) ON CONFLICT (id) DO NOTHING", [
        m.id,
        m,
      ]);
      n += r.rowCount;
    }
    console.log(`  messages         : ${liste.length} lus, ${n} insérés`);
    total += n;
  }

  // 6) Progression — progress.json : { [email]: { [slug]: number[] } }
  {
    const tous = lireJson("progress.json", {});
    const entrees = Object.entries(tous).filter(
      ([email, v]) => EMAIL_RE.test(email) && v && typeof v === "object",
    );
    let n = 0;
    for (const [email, doc] of entrees) {
      const r = await c.query("INSERT INTO progres (cle, doc) VALUES ($1, $2) ON CONFLICT (cle) DO NOTHING", [
        email.trim().toLowerCase(),
        doc,
      ]);
      n += r.rowCount;
    }
    console.log(`  progres          : ${entrees.length} lus, ${n} insérés`);
    total += n;
  }

  // 7) Numéros vérifiés — phones.json : TelephoneVerifie[]
  {
    const liste = lireJson("phones.json", []).filter((t) => t && typeof t.telephone === "string");
    let n = 0;
    for (const t of liste) {
      const r = await c.query(
        "INSERT INTO telephones_verifies (telephone, doc) VALUES ($1, $2) ON CONFLICT (telephone) DO NOTHING",
        [t.telephone, t],
      );
      n += r.rowCount;
    }
    console.log(`  telephones       : ${liste.length} lus, ${n} insérés`);
    total += n;
  }

  // 8) Historique d'envois OTP — otp-envois.json : { [tel]: number[] }
  {
    const tous = lireJson("otp-envois.json", {});
    const entrees = Object.entries(tous).filter(
      ([tel, v]) => tel && Array.isArray(v) && v.length,
    );
    let n = 0;
    for (const [tel, instants] of entrees) {
      const r = await c.query(
        "INSERT INTO otp_envois (telephone, instants) VALUES ($1, $2::bigint[]) ON CONFLICT (telephone) DO NOTHING",
        [tel, instants],
      );
      n += r.rowCount;
    }
    console.log(`  otp_envois       : ${entrees.length} lus, ${n} insérés`);
    total += n;
  }

  // 9) Jetons révoqués — revoked.json : { jti, exp }[] (seulement non expirés)
  {
    const liste = lireJson("revoked.json", []).filter(
      (r) => r && typeof r.jti === "string" && typeof r.exp === "number" && r.exp > Date.now(),
    );
    let n = 0;
    for (const r of liste) {
      const res = await c.query(
        "INSERT INTO jetons_revoques (jti, exp) VALUES ($1, $2) ON CONFLICT (jti) DO NOTHING",
        [r.jti, r.exp],
      );
      n += res.rowCount;
    }
    console.log(`  jetons_revoques  : ${liste.length} lus, ${n} insérés`);
    total += n;
  }

  // 10) Demandes de téléchargement des ressources gratuites —
  // demandes-gratuites.json : DemandeTelechargement[] (archive si le fichier
  // existe ; en production il n'a jamais pu être écrit — EACCES — d'où le
  // passage de ce registre à PostgreSQL).
  {
    const liste = lireJson("demandes-gratuites.json", []).filter(
      (d) => d && typeof d.telephone === "string" && typeof d.ressource === "string",
    );
    let n = 0;
    for (const d of liste) {
      const instant = Date.parse(d.date);
      const id = `dem_mig_${d.telephone}_${d.ressource}_${d.date}`;
      const res = await c.query(
        "INSERT INTO demandes_gratuites (id, telephone, ressource, instant, doc) VALUES ($1, $2, $3, $4, $5) " +
          "ON CONFLICT (id) DO NOTHING",
        [id, d.telephone, d.ressource, Number.isFinite(instant) ? instant : Date.now(), d],
      );
      n += res.rowCount;
    }
    console.log(`  demandes_gratuites: ${liste.length} lus, ${n} insérés`);
    total += n;
  }

  // 11) Codes OTP en attente — volontairement IGNORÉS : leur durée de vie
  // est de 10 minutes ; les clients peuvent redemander un code.
  console.log("  otp_codes        : ignorés (durée de vie 10 min — redemande possible)");

  await c.end();
  console.log(`\n=== Migration terminée : ${total} ligne(s) insérée(s) ===`);
  console.log("Les fichiers data/*.json restent en place (archive) : rien n'a été supprimé.");
}

main().catch((e) => {
  console.error("\n✘ Échec de la migration :", e.message);
  process.exit(1);
});
