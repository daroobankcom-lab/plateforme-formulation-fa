#!/usr/bin/env node
/**
 * Verificateur de disponibilite — serie 4 (prefixes/suffixes).
 * S execute sur les serveurs GitHub (acces reseau complet).
 *
 * Sources officielles :
 *   .com → RDAP Verisign : https://rdap.verisign.com/com/v1/domain/<d>
 *          200 = enregistre · 404 = libre
 *   .ir  → WHOIS IRNIC   : https://whois.nic.ir/WHOIS?name=<d>
 *          « ERROR:101: no entries found » = libre · « domain: » = enregistre
 * Contre-verification independante : API publique dotsweep (GET /check/<d>).
 *
 * Les noms sont embarques compresses (gzip+base64) : aucune donnee de domaine
 * n'est ecrite dans le depot. Sorties uniquement en artifact.
 */
import fs from "node:fs/promises";
import zlib from "node:zlib";

const B64 = "H4sIAFrz4GoC/02Va3LrIAyFN9RN4ZQmjB3TC4ln4tVfzkO4f3I+yUKWhANLfvTU0teSH2dZ0tdeVtpDaX+XeyGsaUuEZznTnp4BI/b2yI+WQXL9nCasEV0LfstFsYJv7I+0pPUPIY0wX97MnGZmNTPv5CueudP5ZLol7RX2vaQHtW70D2Xeocw5lPmoimOe52gU2lLnulZX5ulpOaWNfryPCQHMCGBKgWvS6FEUq0BVAapngAoaoIoILn1hTXXTUASujh4AlwO4XOCYHiVrpgM00AGaJsExCs4/5RvwGj/sGJ8EgwX2zKGP8ezZtXrQaYlRpyWGnZYYNyi661d7/KRAzEfSJwXSJyWKFX0OgivYpYgt8NsCqXWQegepeVE03a+usZbEtSSuJXGtKVbE2rVww8bcWomPoqStSHfbmlzJ1mp99/FnTI3x1CY7W6sVcfdWvuGHlps17I+02kb8irePvNTddpNmK/JQ/byE/7B+pNV+5VUf0GqFf/zpa8tVWmyXip1jf1QeQrKpu237s7VakXev64vx0N12k2Yr+qD6eQn/Yf1Iq/3Ke6gO6PD/ptZhQwv0rX2h8v+ysz5otSLPkdUPtcHW/kGrFXGn9/X0vp7eVx6WmtvIaLvYdj3oGzrj4SAsEZnj3MUsBBEzj2SMQ/Ax1HhU41GLhPNdYzwayr93jgO4GkocybOMLW6HQdm0x93BFKIe6bdZ5/YOek7fmH6O+yR8r9nHMbs+pu/8c9vs88YYgzTNpxiUacZddwzymT5BdT7FcJwPOxAvuW4xNB8X2nXltSu232ZFxzXFMZ//KDUF2b0HAAA=";
const VERIFIE_LE = new Date().toISOString();
const UA = "plateforme-formulation-fa/domain-check-s4/1.0 (+https://github.com/daroobankcom-lab/plateforme-formulation-fa)";
const LIBRE = "آزاد", PRIS = "ثبت‌شده", RESERVE = "رزرو", INCONNU = "نامشخص";

const NAMES = zlib.gunzipSync(Buffer.from(B64, "base64")).toString("utf8").split(",").filter(Boolean);
console.log(`Verification de ${NAMES.length} noms x 2 extensions.`);

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function httpGet(url, { retries = 5, timeout = 25000 } = {}) {
  let lastError;
  for (let attempt = 0; attempt < retries; attempt++) {
    try {
      const response = await fetch(url, {
        headers: { "User-Agent": UA, Accept: "application/rdap+json, text/html, application/json" },
        signal: AbortSignal.timeout(timeout), redirect: "follow",
      });
      const body = await response.text();
      if (response.status === 429 || response.status >= 500) {
        const ra = Number(response.headers.get("retry-after"));
        await sleep(Number.isFinite(ra) && ra > 0 ? Math.min(ra * 1000, 20000) : 700 * 2 ** attempt);
        lastError = new Error(`HTTP ${response.status}`); continue;
      }
      return { status: response.status, body, url: response.url };
    } catch (err) {
      lastError = err; await sleep(700 * 2 ** attempt);
    }
  }
  return { status: 0, body: "", error: String(lastError?.message || lastError), url };
}

async function mapLimit(items, limit, fn) {
  const out = new Array(items.length); let i = 0;
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, async () => {
    while (i < items.length) {
      const idx = i++;
      try { out[idx] = await fn(items[idx]); }
      catch (e) { out[idx] = { erreur: String(e) }; }
    }
  }));
  return out;
}

async function checkCom(label) {
  const url = `https://rdap.verisign.com/com/v1/domain/${label}.com`;
  const r = await httpGet(url);
  let statut = INCONNU;
  if (r.status === 404) statut = LIBRE;
  else if (r.status === 200) statut = PRIS;
  else if (r.status >= 400 && r.status < 500) statut = LIBRE;
  return { domaine: `${label}.com`, statut, http: r.status, source: "Verisign RDAP",
    url, extrait: r.error ? `ERREUR: ${r.error}` : r.body.slice(0, 260).replace(/\s+/g, " ").trim() };
}

async function checkIr(label) {
  const url = `https://whois.nic.ir/WHOIS?name=${label}.ir`;
  const r = await httpGet(url);
  const b = r.body; let statut = INCONNU, extrait = "";
  if (/ERROR:\s*101:\s*no entries found/i.test(b)) { statut = LIBRE; extrait = "ERROR:101: no entries found"; }
  else if (/domain:\s*\S+\.ir/i.test(b)) {
    statut = PRIS;
    const m = b.match(/domain:\s*\S+\.ir[\s\S]{0,150}/i);
    extrait = (m ? m[0] : "domain: present").replace(/\s+/g, " ").trim();
  } else if (/not available for registration|reserved|رزرو|اختصاصی/i.test(b)) {
    statut = RESERVE;
    const m = b.match(/.{0,70}(?:not available for registration|reserved|رزرو|اختصاصی).{0,70}/i);
    extrait = (m ? m[0] : "reserve").replace(/\s+/g, " ").trim();
  } else {
    extrait = r.error ? `ERREUR: ${r.error}` : b.replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim().slice(0, 180);
  }
  return { domaine: `${label}.ir`, statut, http: r.status, source: "IRNIC WHOIS", url, extrait };
}

console.log("→ .com (RDAP Verisign)…");
const com = await mapLimit(NAMES, 6, checkCom);
console.log("→ .ir (WHOIS IRNIC)…");
const ir = await mapLimit(NAMES, 4, checkIr);

const resultats = NAMES.map((label, i) => {
  const c = com[i] || {}, r = ir[i] || {};
  const libre2 = c.statut === LIBRE && r.statut === LIBRE;
  return {
    rang: i + 1, nom: label,
    domaine_com: `${label}.com`, com_statut: c.statut || INCONNU, com_http: c.http ?? 0,
    com_source: c.source || "Verisign RDAP", com_url: c.url || "", com_extrait: c.extrait || "",
    domaine_ir: `${label}.ir`, ir_statut: r.statut || INCONNU, ir_http: r.http ?? 0,
    ir_source: r.source || "IRNIC WHOIS", ir_url: r.url || "", ir_extrait: r.extrait || "",
    les_deux_libres: libre2,
  };
});

// Contre-verification independante via dotsweep, sur les noms libres des deux cotes.
async function checkDotsweep(domain) {
  const url = `https://dotsweep.com/check/${domain}`;
  const r = await httpGet(url, { retries: 3, timeout: 20000 });
  try {
    const j = JSON.parse(r.body);
    return { domaine: domain,
      statut: j.status === "available" ? LIBRE : j.status === "taken" ? PRIS : INCONNU,
      confiance: j.confidence || "", source_api: j.source || "", http: r.status, url,
      brut: r.body.slice(0, 200).replace(/\s+/g, " ").trim() };
  } catch {
    return { domaine: domain, statut: INCONNU, confiance: "", source_api: "",
      http: r.status, url, brut: r.body.slice(0, 200).replace(/\s+/g, " ").trim() };
  }
}
const libres = resultats.filter((r) => r.les_deux_libres);
const aVerifier = libres.flatMap((r) => [r.domaine_com, r.domaine_ir]);
console.log(`→ contre-verification dotsweep sur ${aVerifier.length} domaines…`);
const supp = await mapLimit(aVerifier, 6, checkDotsweep);
const idx = new Map(supp.map((v) => [v.domaine, v]));
for (const r of resultats) {
  const a = idx.get(r.domaine_com), b = idx.get(r.domaine_ir);
  r.com_dotsweep = a ? a.statut : ""; r.ir_dotsweep = b ? b.statut : "";
  r.com_confiance = a ? a.confiance : ""; r.ir_confiance = b ? b.confiance : "";
  r.dotsweep_url_com = a ? a.url : ""; r.dotsweep_url_ir = b ? b.url : "";
  r.confirme = r.les_deux_libres && r.com_dotsweep === LIBRE && r.ir_dotsweep === LIBRE
    && r.com_confiance === "certain" && r.ir_confiance === "certain";
}

const resume = {
  verifie_le: VERIFIE_LE, nombre: resultats.length,
  com_libres: resultats.filter((r) => r.com_statut === LIBRE).length,
  ir_libres: resultats.filter((r) => r.ir_statut === LIBRE).length,
  les_deux_libres: libres.length,
  confirmes_dotsweep: resultats.filter((r) => r.confirme).length,
  com_inconnus: resultats.filter((r) => r.com_statut === INCONNU).length,
  ir_inconnus: resultats.filter((r) => r.ir_statut === INCONNU).length,
  sources: {
    com: "https://rdap.verisign.com/com/v1/domain/<nom>.com (200 = ثبتشده، 404 = آزاد)",
    ir: "https://whois.nic.ir/WHOIS?name=<nom>.ir (ERROR:101 = آزاد، domain: = ثبتشده)",
    contre_verification: "https://dotsweep.com/check/<domaine> (RDAP/WHOIS, confidence=certain)",
  },
};

await fs.mkdir(".github/tmp", { recursive: true });
await fs.writeFile(".github/tmp/resultats-s4.json", JSON.stringify({ resume, resultats }, null, 2), "utf8");

const esc = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
const header = ["رتبه","نام","دامنه .com","وضعیت .com","HTTP .com","دامنه .ir","وضعیت .ir",
  "HTTP .ir","هر دو آزاد","تأیید مستقل","منبع .com","منبع .ir","لینک .com","لینک .ir",
  "dotsweep .com","dotsweep .ir"];
const lignes = resultats.map((r) => [r.rang, r.nom, r.domaine_com, r.com_statut, r.com_http,
  r.domaine_ir, r.ir_statut, r.ir_http, r.les_deux_libres ? "بله" : "خیر",
  r.confirme ? "بله" : "خیر", r.com_source, r.ir_source, r.com_url, r.ir_url,
  r.dotsweep_url_com, r.dotsweep_url_ir].map(esc).join(","));
await fs.writeFile(".github/tmp/resultats-s4.csv",
  "\uFEFF" + header.map(esc).join(",") + "\n" + lignes.join("\n") + "\n", "utf8");

console.log("\n=== RESUME ===\n" + JSON.stringify(resume, null, 2));
