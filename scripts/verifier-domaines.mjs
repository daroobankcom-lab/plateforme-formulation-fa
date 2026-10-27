#!/usr/bin/env node
/**
 * Vérificateur de disponibilité de noms de domaine — lot de 100 candidats persans.
 *
 * Sources officielles (aucune API payante, aucune clé) :
 *   .com  → RDAP du registre Verisign : https://rdap.verisign.com/com/v1/domain/<domaine>
 *           200 = enregistré · 404 = libre · 429 = à réessayer
 *   .ir   → WHOIS officiel IRNIC (interface web) : https://whois.nic.ir/WHOIS?name=<domaine>
 *           « ERROR:101: no entries found » = libre · ligne « domain: » = enregistré
 *           « not available for registration » / « Bad query » = réservé / invalide
 *           Repli : WHOIS port 43 sur whois.nic.ir, puis DNS (indice seulement).
 *
 * Sorties : docs/domaines/resultats-verification.csv  (tableur, UTF-8 BOM)
 *           docs/domaines/resultats-verification.json (données + extraits bruts)
 *
 * Usage : node scripts/verifier-domaines.mjs
 *         node scripts/verifier-domaines.mjs --input docs/domaines/candidats-100.json
 */

import fs from "node:fs/promises";
import net from "node:net";
import path from "node:path";
import { setTimeout as sleep } from "node:timers/promises";

const ROOT = path.resolve(process.cwd());
const argInput = process.argv.indexOf("--input");
const INPUT = argInput > -1 ? process.argv[argInput + 1] : "docs/domaines/candidats-100.json";
const OUT_CSV = path.join(ROOT, "docs/domaines/resultats-verification.csv");
const OUT_JSON = path.join(ROOT, "docs/domaines/resultats-verification.json");

const UA = "plateforme-formulation-fa/domain-check/1.0 (+https://github.com/daroobankcom-lab/plateforme-formulation-fa)";
const VERIFIE_LE = new Date().toISOString();

const LIBRE = "آزاد";
const PRIS = "ثبت‌شده";
const RESERVE = "رزرو/غیرقابل ثبت";
const CONDITIONNEL = "مشروط/رزرو";
const INCONNU = "نامشخص";

/* ------------------------------------------------------------------ outils */

async function httpGet(url, { retries = 5, timeout = 20000 } = {}) {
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
          : 800 * 2 ** attempt;
        lastError = new Error(`HTTP ${response.status}`);
        await sleep(wait);
        continue;
      }
      return { status: response.status, body, url: response.url || url };
    } catch (error) {
      lastError = error;
      await sleep(600 * 2 ** attempt);
    }
  }
  return { status: 0, body: "", error: String(lastError?.message || lastError), url };
}

function whois43(domain, host = "whois.nic.ir", port = 43) {
  return new Promise((resolve, reject) => {
    const socket = net.createConnection({ host, port });
    let data = "";
    socket.setEncoding("utf8");
    socket.setTimeout(15000);
    socket.on("connect", () => socket.write(domain + "\r\n"));
    socket.on("data", (chunk) => { data += chunk; });
    socket.on("end", () => resolve(data));
    socket.on("timeout", () => { socket.destroy(); reject(new Error("WHOIS 43 timeout")); });
    socket.on("error", reject);
  });
}

async function mapLimit(items, limit, worker, pauseMs = 0) {
  const results = new Array(items.length);
  let cursor = 0;
  const runners = Array.from({ length: Math.min(limit, items.length) }, async (_, runnerIndex) => {
    if (pauseMs) await sleep(runnerIndex * pauseMs);
    while (true) {
      const index = cursor++;
      if (index >= items.length) break;
      try {
        results[index] = await worker(items[index], index);
      } catch (error) {
        results[index] = { status: INCONNU, error: String(error?.message || error) };
      }
      if (pauseMs) await sleep(pauseMs);
    }
  });
  await Promise.all(runners);
  return results;
}

function extraireVcard(entite) {
  try {
    const props = entite.vcardArray?.[1] || [];
    const fn = props.find((p) => p[0] === "fn");
    return fn?.[3] || "";
  } catch { return ""; }
}

function evenement(obj, action) {
  return (obj.events || []).find((e) => e.eventAction === action)?.eventDate || "";
}

/* ------------------------------------------------------------------- .com */

async function verifierCom(candidat) {
  const domaine = candidat.domain_com;
  const url = `https://rdap.verisign.com/com/v1/domain/${domaine}`;
  const reponse = await httpGet(url);

  if (reponse.status === 404) {
    return { domaine, statut: LIBRE, preuve: url, http: 404, extrait: "(404 — aucun objet RDAP)" };
  }
  if (reponse.status !== 200) {
    return { domaine, statut: INCONNU, preuve: url, http: reponse.status, extrait: reponse.error || reponse.body.slice(0, 200) };
  }
  let data;
  try { data = JSON.parse(reponse.body); } catch {
    return { domaine, statut: INCONNU, preuve: url, http: 200, extrait: "réponse RDAP non JSON" };
  }
  if (data.errorCode) {
    return { domaine, statut: data.errorCode === 404 ? LIBRE : INCONNU, preuve: url, http: 200, extrait: String(data.title || "") };
  }
  const registrar = (data.entities || [])
    .filter((e) => (e.roles || []).includes("registrar"))
    .map(extraireVcard).filter(Boolean).join(", ");
  return {
    domaine,
    statut: PRIS,
    preuve: url,
    http: 200,
    registrar,
    creation: evenement(data, "registration"),
    expiration: evenement(data, "expiration"),
    statuts_epp: (data.status || []).join("; "),
    nameservers: (data.nameservers || []).map((n) => n.ldhName).join(", "),
    extrait: `ldhName=${data.ldhName || domaine}`,
  };
}

/* -------------------------------------------------------------------- .ir */

function interpreterIrnic(texte) {
  if (/ERROR:101:\s*no entries found/i.test(texte)) {
    return { statut: LIBRE, detail: "ERROR:101: no entries found" };
  }
  // Certains noms existent dans la base IRNIC sans être attribués : ils sont
  // réservés (ou soumis à conditions, ex. noms proches d'une banque).
  if (/only available for registration under certain conditions/i.test(texte)) {
    return { statut: CONDITIONNEL, detail: "This domain is only available for registration under certain conditions (réservé IRNIC)" };
  }
  if (/not available for registration/i.test(texte)) {
    return { statut: RESERVE, detail: "not available for registration (réservé IRNIC)" };
  }
  if (/bad query/i.test(texte)) {
    return { statut: RESERVE, detail: "Bad query (nom non conforme aux règles IRNIC)" };
  }
  if (/^domain:\s*\S+/im.test(texte)) {
    return { statut: PRIS, detail: "entrée « domain: » présente dans la base IRNIC" };
  }
  return null;
}

async function verifierIr(candidat) {
  const domaine = candidat.domain_ir;
  const url = `https://whois.nic.ir/WHOIS?name=${encodeURIComponent(domaine)}`;
  const reponse = await httpGet(url, { retries: 4 });

  let trouve = reponse.body ? interpreterIrnic(reponse.body) : null;
  let source = "WHOIS web IRNIC";
  let extrait = reponse.body.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim().slice(0, 2500);

  if (!trouve) {
    try {
      const brut = await whois43(domaine);
      trouve = interpreterIrnic(brut);
      if (trouve) {
        source = "WHOIS port 43 whois.nic.ir";
        extrait = brut.replace(/\s+/g, " ").trim().slice(0, 2500);
      }
    } catch (error) {
      extrait += ` | repli 43: ${String(error?.message || error)}`;
    }
  }
  if (!trouve) {
    // Dernier indice : délégation DNS (non décisif, explicitement marqué).
    const dns = await httpGet(`https://dns.google/resolve?name=${encodeURIComponent(domaine)}&type=NS`, { retries: 2 });
    try {
      const parsed = JSON.parse(dns.body);
      const aNS = (parsed.Answer || []).some((a) => a.type === 2);
      return {
        domaine, statut: INCONNU, preuve: url, source: `${source} + DNS`,
        detail: aNS ? "serveurs de noms présents (indice DNS)" : "aucun serveur de noms (indice DNS)",
        extrait: dns.body.slice(0, 200),
      };
    } catch {
      return { domaine, statut: INCONNU, preuve: url, source, detail: "réponses non interprétables", extrait };
    }
  }
  return { domaine, statut: trouve.statut, preuve: url, source, detail: trouve.detail, extrait };
}

/* ------------------------------------------------------------------ score */

function scoreFinal(candidat, com, ir) {
  let s = Number(candidat.score_editorial) || 3;
  if (com.statut === LIBRE) s += 2; else if (com.statut === PRIS) s -= 2;
  if (ir.statut === LIBRE) s += 1; else if ([PRIS, RESERVE, CONDITIONNEL].includes(ir.statut)) s -= 1;
  if (com.statut === LIBRE && ir.statut === LIBRE) s += 1;
  if (candidat.longueur > 12) s -= 1;
  if (/formul|noskhe|dastoor|krem|poost|dars|maharat/.test(candidat.latin)) s += 0.5;
  return Math.round(s * 10) / 10;
}

/* --------------------------------------------------------------------- CSV */

function csvCell(value) {
  const s = String(value ?? "").replace(/"/g, '""');
  return `"${s}"`;
}

function toCsv(rows, columns) {
  return "\uFEFF" + [columns.map((c) => csvCell(c.titre)).join(",")]
    .concat(rows.map((row, i) => columns.map((c) => csvCell(c.get(row, i))).join(",")))
    .join("\r\n") + "\r\n";
}

/* -------------------------------------------------------------------- main */

const FROM_JSON = process.argv.includes("--from-json");
const source = JSON.parse(await fs.readFile(path.join(ROOT, INPUT), "utf8"));
const candidats = source.candidats;

const columns = [
  { titre: "رتبه", get: (r, i) => i + 1 },
  { titre: "id", get: (r) => r.id },
  { titre: "نام فارسی", get: (r) => r.fa },
  { titre: "نوشتار لاتین", get: (r) => r.latin },
  { titre: "معنی", get: (r) => r.sens },
  { titre: "خانواده", get: (r) => r.famille },
  { titre: "طول", get: (r) => r.longueur },
  { titre: "امتیاز نام", get: (r) => r.score_editorial },
  { titre: "اولویت نهایی", get: (r) => r.priorite },
  { titre: "دامنه .com", get: (r) => r.com.domaine },
  { titre: "وضعیت .com", get: (r) => r.com.statut },
  { titre: "سند .com (RDAP)", get: (r) => r.com.preuve },
  { titre: "registrar .com", get: (r) => r.com.registrar || "" },
  { titre: "تاریخ ثبت .com", get: (r) => r.com.creation || "" },
  { titre: "انقضا .com", get: (r) => r.com.expiration || "" },
  { titre: "دامنه .ir", get: (r) => r.ir.domaine },
  { titre: "وضعیت .ir", get: (r) => r.ir.statut },
  { titre: "سند .ir (IRNIC)", get: (r) => r.ir.preuve },
  { titre: "منبع استعلام .ir", get: (r) => r.ir.source || "" },
  { titre: "جزئیات .ir", get: (r) => r.ir.detail || "" },
  { titre: "زمان استعلام (UTC)", get: (r) => r.verifie_le },
];

let rows;
let horodatage = VERIFIE_LE;

if (FROM_JSON) {
  // Mode hors-ligne : reconstruit uniquement le CSV depuis le dernier JSON.
  const precedent = JSON.parse(await fs.readFile(OUT_JSON, "utf8"));
  rows = precedent.resultats;
  horodatage = precedent.verifie_le;
  console.log(`Reconstruction du CSV depuis ${path.relative(ROOT, OUT_JSON)} (${rows.length} lignes, sans nouvel appel réseau).`);
} else {
  console.log(`Vérification de ${candidats.length} candidats — .com (RDAP Verisign) + .ir (WHOIS IRNIC)`);
  console.log(`Horodatage UTC : ${VERIFIE_LE}`);

  const comResults = await mapLimit(candidats, 4, verifierCom, 220);
  console.log(`  .com : ${comResults.filter((r) => r.statut === LIBRE).length} libres, ${comResults.filter((r) => r.statut === PRIS).length} pris, ${comResults.filter((r) => r.statut === INCONNU).length} incertains`);

  const irResults = await mapLimit(candidats, 4, verifierIr, 250);
  console.log(`  .ir  : ${irResults.filter((r) => r.statut === LIBRE).length} libres, ${irResults.filter((r) => r.statut === PRIS).length} pris, ${irResults.filter((r) => [RESERVE, CONDITIONNEL].includes(r.statut)).length} réservés/conditionnels, ${irResults.filter((r) => r.statut === INCONNU).length} incertains`);

  rows = candidats.map((c, i) => {
    const com = comResults[i] || {};
    const ir = irResults[i] || {};
    return {
      ...c,
      com: { ...com, preuve: com.preuve || `https://rdap.verisign.com/com/v1/domain/${c.domain_com}` },
      ir: { ...ir, preuve: ir.preuve || `https://whois.nic.ir/WHOIS?name=${c.domain_ir}` },
      priorite: scoreFinal(c, com, ir),
      verifie_le: VERIFIE_LE,
    };
  }).sort((a, b) => b.priorite - a.priorite || a.id - b.id);
}

await fs.mkdir(path.join(ROOT, "docs/domaines"), { recursive: true });
await fs.writeFile(OUT_CSV, toCsv(rows, columns), "utf8");
if (!FROM_JSON) {
  await fs.writeFile(OUT_JSON, JSON.stringify({
    verifie_le: horodatage,
    methode: {
      com: "RDAP registre Verisign — 404 = libre, 200 = enregistré",
      ir: "WHOIS officiel IRNIC (web, repli port 43, repli DNS)",
      limites: "Disponibilité indicative à l'instant T ; confirmer au moment de l'achat chez le registrar, et vérifier la marque déposée (classes 3 et 41).",
    },
    resultats: rows,
  }, null, 2) + "\n", "utf8");
}

console.log("\nTop 15 :");
rows.slice(0, 15).forEach((r, i) => {
  console.log(`${String(i + 1).padStart(2)}. ${r.fa.padEnd(14)} ${r.latin.padEnd(15)} .com=${(r.com.statut || "").padEnd(9)} .ir=${(r.ir.statut || "").padEnd(9)} priorité=${r.priorite}`);
});
console.log(`\nÉcrit : ${path.relative(ROOT, OUT_CSV)}\nÉcrit : ${path.relative(ROOT, OUT_JSON)}`);
