#!/usr/bin/env node
/**
 * Vérificateur de disponibilité — série 4 (préfixes/suffixes).
 *
 * Sources officielles uniquement, interrogées depuis les serveurs GitHub
 * (accès réseau complet) :
 *   .com → RDAP du registre Verisign : https://rdap.verisign.com/com/v1/domain/<domaine>
 *          200 = enregistré · 404 = libre · 429/5xx = à réessayer
 *   .ir  → WHOIS officiel IRNIC (interface web) : https://whois.nic.ir/WHOIS?name=<domaine>
 *          « ERROR:101: no entries found » = libre · ligne « domain: » = enregistré
 *          « not available for registration » / « reserved » = réservé
 *
 * Les noms passent par l'entrée `names` du workflow_dispatch (séparés par des virgules),
 * donc AUCUNE donnée de domaine n'est stockée dans le dépôt.
 *
 * Sorties : .github/tmp/resultats-s4.json  (données + extraits bruts)
 *           .github/tmp/resultats-s4.csv   (tableur UTF-8 BOM)
 */
import fs from "node:fs/promises";
import path from "node:path";
import { setTimeout as sleep } from "node:timers/promises";

const UA = "plateforme-formulation-fa/domain-check-s4/1.0 (+https://github.com/daroobankcom-lab/plateforme-formulation-fa)";
const VERIFIE_LE = new Date().toISOString();

const LIBRE = "آزاد";
const PRIS = "ثبت‌شده";
const RESERVE = "رزرو/غیرقابل ثبت";
const INCONNU = "نامشخص";

const names = (process.env.NAMES || "")
  .split(",")
  .map((s) => s.trim().toLowerCase())
  .filter((s) => /^[a-z][a-z0-9]{5,13}$/.test(s));

if (!names.length) {
  console.error("Aucun nom valide fourni dans NAMES.");
  process.exit(1);
}
// Dédupliquer en conservant l'ordre
const uniques = [...new Set(names)];
console.log(`Vérification de ${uniques.length} noms × 2 extensions = ${uniques.length * 2} requêtes.`);

async function httpGet(url, { retries = 5, timeout = 25000 } = {}) {
  let lastError;
  for (let attempt = 0; attempt < retries; attempt++) {
    try {
      const response = await fetch(url, {
        headers: { "User-Agent": UA, Accept: "application/rdap+json, text/html, application/json" },
        signal: AbortSignal.timeout(timeout),
        redirect: "follow",
      });
      const body = await response.text();
      if (response.status === 429 || response.status >= 500) {
        const retryAfter = Number(response.headers.get("retry-after"));
        const wait = Number.isFinite(retryAfter) && retryAfter > 0
          ? Math.min(retryAfter * 1000, 20000)
          : 700 * 2 ** attempt;
        lastError = new Error(`HTTP ${response.status}`);
        await sleep(wait);
        continue;
      }
      return { status: response.status, body, url: response.url };
    } catch (err) {
      lastError = err;
      await sleep(700 * 2 ** attempt);
    }
  }
  return { status: 0, body: "", error: String(lastError?.message || lastError), url };
}

async function checkCom(label) {
  const url = `https://rdap.verisign.com/com/v1/domain/${label}.com`;
  const r = await httpGet(url);
  let statut = INCONNU;
  if (r.status === 404) statut = LIBRE;
  else if (r.status === 200) statut = PRIS;
  else if (r.status === 429) statut = INCONNU;
  else if (r.status >= 400 && r.status < 500) statut = LIBRE; // 400/404 = pas d'objet
  return {
    domaine: `${label}.com`,
    statut,
    http: r.status,
    source: "Verisign RDAP",
    url,
    extrait: r.error ? `ERREUR: ${r.error}` : r.body.slice(0, 300).replace(/\s+/g, " ").trim(),
  };
}

async function checkIr(label) {
  const url = `https://whois.nic.ir/WHOIS?name=${label}.ir`;
  const r = await httpGet(url);
  const b = r.body;
  let statut = INCONNU;
  let extrait = "";
  if (/ERROR:\s*101:\s*no entries found/i.test(b)) {
    statut = LIBRE;
    extrait = "ERROR:101: no entries found";
  } else if (/domain:\s*\S+\.ir/i.test(b)) {
    statut = PRIS;
    const m = b.match(/domain:\s*\S+\.ir[\s\S]{0,160}/i);
    extrait = (m ? m[0] : "domain: présent").replace(/\s+/g, " ").trim();
  } else if (/not available for registration|reserved|réservé|اختصاصی|رزرو/i.test(b)) {
    statut = RESERVE;
    const m = b.match(/.{0,80}(?:not available for registration|reserved|رزرو|اختصاصی).{0,80}/i);
    extrait = (m ? m[0] : "réservé").replace(/\s+/g, " ").trim();
  } else if (/Bad query|invalid|Error/i.test(b)) {
    statut = RESERVE;
    extrait = b.replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim().slice(0, 200);
  } else {
    extrait = r.error
      ? `ERREUR: ${r.error}`
      : b.replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim().slice(0, 200);
  }
  return {
    domaine: `${label}.ir`,
    statut,
    http: r.status,
    source: "IRNIC WHOIS",
    url,
    extrait,
  };
}

// Concurrence bornée pour ne pas brutaliser les registres
async function mapLimit(items, limit, fn) {
  const out = new Array(items.length);
  let i = 0;
  await Promise.all(
    Array.from({ length: Math.min(limit, items.length) }, async () => {
      while (i < items.length) {
        const idx = i++;
        try { out[idx] = await fn(items[idx], idx); }
        catch (e) { out[idx] = { erreur: String(e) }; }
      }
    })
  );
  return out;
}

console.log("→ .com (RDAP Verisign)…");
const com = await mapLimit(uniques, 5, checkCom);
console.log("→ .ir (WHOIS IRNIC)…");
const ir = await mapLimit(uniques, 3, checkIr);

const resultats = uniques.map((label, i) => {
  const c = com[i] || {};
  const r = ir[i] || {};
  const libre2 = c.statut === LIBRE && r.statut === LIBRE;
  return {
    rang: i + 1,
    nom: label,
    domaine_com: `${label}.com`,
    domaine_ir: `${label}.ir`,
    com_statut: c.statut || INCONNU,
    com_http: c.http ?? 0,
    com_source: c.source || "Verisign RDAP",
    com_url: c.url || "",
    com_extrait: c.extrait || "",
    ir_statut: r.statut || INCONNU,
    ir_http: r.http ?? 0,
    ir_source: r.source || "IRNIC WHOIS",
    ir_url: r.url || "",
    ir_extrait: r.extrait || "",
    les_deux_libres: libre2,
  };
});

// ── Contre-vérification indépendante via l'API publique dotsweep ──
// Uniquement sur les noms déclarés libres par les DEUX registres officiels,
// pour écarter un faux positif dû à un registre momentanément muet.
async function checkDotsweep(domain) {
  const r = await httpGet(`https://dotsweep.com/check/${domain}`, { retries: 3, timeout: 20000 });
  try {
    const j = JSON.parse(r.body);
    return {
      domaine: domain,
      statut: j.status === "available" ? LIBRE : j.status === "taken" ? PRIS : INCONNU,
      confiance: j.confidence || "",
      source_api: j.source || "",
      http: r.status,
      url: `https://dotsweep.com/check/${domain}`,
      brut: r.body.slice(0, 220).replace(/\s+/g, " ").trim(),
    };
  } catch {
    return {
      domaine: domain, statut: INCONNU, confiance: "", source_api: "",
      http: r.status, url: `https://dotsweep.com/check/${domain}`,
      brut: r.body.slice(0, 220).replace(/\s+/g, " ").trim(),
    };
  }
}

const candidatsLibres = resultats.filter((r) => r.les_deux_libres);
const domainesAverifier = candidatsLibres.flatMap((r) => [r.domaine_com, r.domaine_ir]);
console.log(`→ contre-vérification dotsweep sur ${domainesAverifier.length} domaines…`);
const verifSupp = await mapLimit(domainesAverifier, 5, checkDotsweep);
const indexSupp = new Map(verifSupp.map((v) => [v.domaine, v]));
for (const r of resultats) {
  const a = indexSupp.get(r.domaine_com);
  const b = indexSupp.get(r.domaine_ir);
  r.com_dotsweep = a ? a.statut : "";
  r.ir_dotsweep = b ? b.statut : "";
  r.com_confiance = a ? a.confiance : "";
  r.ir_confiance = b ? b.confiance : "";
  r.dotsweep_url_com = a ? a.url : "";
  r.dotsweep_url_ir = b ? b.url : "";
  r.confirme = r.les_deux_libres &&
    r.com_dotsweep === LIBRE && r.ir_dotsweep === LIBRE &&
    r.com_confiance === "certain" && r.ir_confiance === "certain";
}

const resume = {
  verifie_le: VERIFIE_LE,
  nombre: resultats.length,
  com_libres: resultats.filter((r) => r.com_statut === LIBRE).length,
  ir_libres: resultats.filter((r) => r.ir_statut === LIBRE).length,
  les_deux_libres: resultats.filter((r) => r.les_deux_libres).length,
  confirmes_dotsweep: resultats.filter((r) => r.confirme).length,
  com_inconnus: resultats.filter((r) => r.com_statut === INCONNU).length,
  ir_inconnus: resultats.filter((r) => r.ir_statut === INCONNU).length,
  sources: {
    com: "https://rdap.verisign.com/com/v1/domain/<nom>.com (200 = ثبتشده، 404 = آزاد)",
    ir: "https://whois.nic.ir/WHOIS?name=<nom>.ir (ERROR:101 = آزاد، domain: = ثبتشده)",
  },
};

await fs.mkdir(".github/tmp", { recursive: true });
await fs.writeFile(".github/tmp/resultats-s4.json",
  JSON.stringify({ resume, resultats }, null, 2), "utf8");

const esc = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
const header = ["رتبه","نام","دامنه .com","وضعیت .com","HTTP .com","دامنه .ir",
  "وضعیت .ir","HTTP .ir","هر دو آزاد","تأیید مستقل","منبع .com","منبع .ir",
  "لینک بررسی .com","لینک بررسی .ir","لینک dotsweep .com","لینک dotsweep .ir"];
const lignes = resultats.map((r) => [
  r.rang, r.nom, r.domaine_com, r.com_statut, r.com_http,
  r.domaine_ir, r.ir_statut, r.ir_http, r.les_deux_libres ? "بله" : "خیر",
  r.confirme ? "بله" : "خیر",
  r.com_source, r.ir_source, r.com_url, r.ir_url,
  r.dotsweep_url_com, r.dotsweep_url_ir,
].map(esc).join(","));
await fs.writeFile(".github/tmp/resultats-s4.csv",
  "\uFEFF" + header.map(esc).join(",") + "\n" + lignes.join("\n") + "\n", "utf8");

console.log("\n=== RÉSUMÉ ===");
console.log(JSON.stringify(resume, null, 2));
