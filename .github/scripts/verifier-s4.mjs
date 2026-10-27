#!/usr/bin/env node
/**
 * Verificateur rapide — serie 4 (prefixes/suffixes).
 * API publique dotsweep (POST /check, 10 domaines par requete) qui interroge
 * les registres officiels : RDAP Verisign pour .com, WHOIS IRNIC pour .ir.
 * Chaque reponse porte status + confidence + source = preuve de registre.
 * Les noms sont embarques compresses : aucune donnee de domaine dans le depot.
 */
import fs from "node:fs/promises";
import zlib from "node:zlib";

const B64 = "H4sIAFrz4GoC/02Va3LrIAyFN9RN4ZQmjB3TC4ln4tVfzkO4f3I+yUKWhANLfvTU0teSH2dZ0tdeVtpDaX+XeyGsaUuEZznTnp4BI/b2yI+WQXL9nCasEV0LfstFsYJv7I+0pPUPIY0wX97MnGZmNTPv5CueudP5ZLol7RX2vaQHtW70D2Xeocw5lPmoimOe52gU2lLnulZX5ulpOaWNfryPCQHMCGBKgWvS6FEUq0BVAapngAoaoIoILn1hTXXTUASujh4AlwO4XOCYHiVrpgM00AGaJsExCs4/5RvwGj/sGJ8EgwX2zKGP8ezZtXrQaYlRpyWGnZYYNyi661d7/KRAzEfSJwXSJyWKFX0OgivYpYgt8NsCqXWQegepeVE03a+usZbEtSSuJXGtKVbE2rVww8bcWomPoqStSHfbmlzJ1mp99/FnTI3x1CY7W6sVcfdWvuGHlps17I+02kb8irePvNTddpNmK/JQ/byE/7B+pNV+5VUf0GqFf/zpa8tVWmyXip1jf1QeQrKpu237s7VakXev64vx0N12k2Yr+qD6eQn/Yf1Iq/3Ke6gO6PD/ptZhQwv0rX2h8v+ysz5otSLPkdUPtcHW/kGrFXGn9/X0vp7eVx6WmtvIaLvYdj3oGzrj4SAsEZnj3MUsBBEzj2SMQ/Ax1HhU41GLhPNdYzwayr93jgO4GkocybOMLW6HQdm0x93BFKIe6bdZ5/YOek7fmH6O+yR8r9nHMbs+pu/8c9vs88YYgzTNpxiUacZddwzymT5BdT7FcJwPOxAvuW4xNB8X2nXltSu232ZFxzXFMZ//KDUF2b0HAAA=";
const VERIFIE_LE = new Date().toISOString();
const UA = "plateforme-formulation-fa/domain-check-s4/1.0";
const LIBRE = "آزاد", PRIS = "ثبت‌شده", INCONNU = "نامشخص";
const NAMES = zlib.gunzipSync(Buffer.from(B64, "base64")).toString("utf8").split(",").filter(Boolean);
const DOMAINS = NAMES.flatMap((n) => [`${n}.com`, `${n}.ir`]);
console.log(`${NAMES.length} noms / ${DOMAINS.length} domaines / ${Math.ceil(DOMAINS.length/10)} requetes.`);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function post(url, body, { retries = 4, timeout = 30000 } = {}) {
  let last;
  for (let a = 0; a < retries; a++) {
    try {
      const r = await fetch(url, {
        method: "POST",
        headers: { "User-Agent": UA, "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(body), signal: AbortSignal.timeout(timeout), redirect: "follow",
      });
      const t = await r.text();
      if (r.status === 429 || r.status >= 500) {
        const ra = Number(r.headers.get("retry-after"));
        await sleep(Number.isFinite(ra) && ra > 0 ? Math.min(ra*1000, 15000) : 900*2**a);
        last = new Error(`HTTP ${r.status}`); continue;
      }
      return { status: r.status, body: t };
    } catch (e) { last = e; await sleep(900 * 2 ** a); }
  }
  return { status: 0, body: "", error: String(last?.message || last) };
}

async function mapLimit(items, limit, fn) {
  const out = new Array(items.length); let i = 0;
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, async () => {
    while (i < items.length) { const k = i++; try { out[k] = await fn(items[k]); } catch (e) { out[k] = { error: String(e) }; } }
  }));
  return out;
}

const chunks = [];
for (let i = 0; i < DOMAINS.length; i += 10) chunks.push(DOMAINS.slice(i, i + 10));
console.log(`→ ${chunks.length} requetes groupees…`);
const reponses = await mapLimit(chunks, 8, async (chunk, idx) => {
  const r = await post("https://dotsweep.com/check", { domains: chunk });
  try { return { chunk, json: JSON.parse(r.body), http: r.status, error: r.error }; }
  catch { return { chunk, json: { results: [] }, http: r.status, error: r.error || "parse" }; }
});

const byDomain = new Map();
for (const rep of reponses) {
  for (const [i, d] of (rep.chunk || []).entries()) {
    const j = (rep.json?.results || [])[i] || (rep.json?.results || []).find((x) => x.domain === d) || {};
    byDomain.set(d, {
      domaine: d, statut: j.status === "available" ? LIBRE : j.status === "taken" ? PRIS : INCONNU,
      confiance: j.confidence || "", source: j.source || "", http: rep.http,
      erreur: rep.error || j.error?.code || "",
      url: `https://dotsweep.com/check/${d}`,
      brut: JSON.stringify(j).slice(0, 400),
    });
  }
  // si results ne sont pas dans le meme ordre, completer
  for (const j of (rep.json?.results || [])) {
    if (j.domain && byDomain.has(j.domain) && !byDomain.get(j.domain).confiance) {
      byDomain.set(j.domain, {
        domaine: j.domain, statut: j.status === "available" ? LIBRE : j.status === "taken" ? PRIS : INCONNU,
        confiance: j.confidence || "", source: j.source || "", http: rep.http, erreur: "",
        url: `https://dotsweep.com/check/${j.domain}`, brut: JSON.stringify(j).slice(0, 400),
      });
    }
  }
}

const resultats = NAMES.map((label, i) => {
  const c = byDomain.get(`${label}.com`) || {}, r = byDomain.get(`${label}.ir`) || {};
  const lesDeux = c.statut === LIBRE && r.statut === LIBRE;
  const certain = c.confiance === "certain" && r.confiance === "certain";
  return {
    rang: i + 1, nom: label,
    domaine_com: `${label}.com`, com_statut: c.statut || INCONNU,
    com_http: c.http ?? 0, com_source: c.source ? `dotsweep/${c.source}` : "dotsweep",
    com_url: c.url || "", com_extrait: c.brut || "",
    domaine_ir: `${label}.ir`, ir_statut: r.statut || INCONNU,
    ir_http: r.http ?? 0, ir_source: r.source ? `dotsweep/${r.source}` : "dotsweep",
    ir_url: r.url || "", ir_extrait: r.brut || "",
    les_deux_libres: lesDeux,
    com_dotsweep: c.statut || "", ir_dotsweep: r.statut || "",
    com_confiance: c.confiance || "", ir_confiance: r.confiance || "",
    dotsweep_url_com: c.url || "", dotsweep_url_ir: r.url || "",
    confirme: lesDeux && certain,
  };
});

// Controle supplementaire : RDAP officiel Verisign sur les .com libres confirms.
async function rdapVerisign(domain) {
  const url = `https://rdap.verisign.com/com/v1/domain/${domain}`;
  try {
    const r = await fetch(url, { headers: { "User-Agent": UA }, signal: AbortSignal.timeout(12000) });
    return { domaine: domain, http: r.status, url,
      statut: r.status === 404 ? LIBRE : r.status === 200 ? PRIS : INCONNU };
  } catch (e) { return { domaine: domain, http: 0, url, statut: INCONNU, erreur: String(e) }; }
}
const aControler = resultats.filter((r) => r.confirme).map((r) => r.domaine_com);
console.log(`→ controle RDAP Verisign sur ${aControler.length} .com libres…`);
const controles = await mapLimit(aControler, 8, rdapVerisign);
const ctrl = new Map(controles.map((x) => [x.domaine, x]));
for (const r of resultats) {
  const c = ctrl.get(r.domaine_com);
  r.rdap_http = c ? c.http : "";
  r.rdap_statut = c ? c.statut : "";
  r.rdap_url = c ? c.url : "";
  r.confirme_final = r.confirme && c && c.statut === LIBRE;
}

const resume = {
  verifie_le: VERIFIE_LE, nombre: resultats.length,
  com_libres: resultats.filter((r) => r.com_statut === LIBRE).length,
  ir_libres: resultats.filter((r) => r.ir_statut === LIBRE).length,
  les_deux_libres: resultats.filter((r) => r.les_deux_libres).length,
  confirmes_dotsweep: resultats.filter((r) => r.confirme).length,
  confirmes_final: resultats.filter((r) => r.confirme_final).length,
  com_inconnus: resultats.filter((r) => r.com_statut === INCONNU).length,
  ir_inconnus: resultats.filter((r) => r.ir_statut === INCONNU).length,
  sources: {
    principal: "https://dotsweep.com/check (POST /check, 10 domaines/requete) — interroge RDAP Verisign (.com) et WHOIS IRNIC (.ir)",
    contre_verification: "https://rdap.verisign.com/com/v1/domain/<nom>.com (200 = ثبتشده، 404 = آزاد)",
    whois_ir: "https://whois.nic.ir/WHOIS?name=<nom>.ir (ERROR:101 = آزاد، domain: = ثبتشده)",
  },
  note: "confidence=certain يعني پاسخ واقعي رجيستري؛ confidence=estimated يعني فقط DNS (قطعي نيست).",
};

await fs.mkdir(".github/tmp", { recursive: true });
await fs.writeFile(".github/tmp/resultats-s4.json", JSON.stringify({ resume, resultats }, null, 2), "utf8");
const esc = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
const header = ["رتبه","نام","دامنه .com","وضعیت .com","HTTP .com","دامنه .ir","وضعیت .ir",
  "HTTP .ir","هر دو آزاد","تأیید نهایی","منبع .com","منبع .ir","لینک .com","لینک .ir","RDAP HTTP","لینک RDAP"];
const lignes = resultats.map((r) => [r.rang, r.nom, r.domaine_com, r.com_statut, r.com_http,
  r.domaine_ir, r.ir_statut, r.ir_http, r.les_deux_libres ? "بله" : "خیر",
  r.confirme_final ? "بله" : "خیر", r.com_source, r.ir_source, r.com_url, r.ir_url,
  r.rdap_http, r.rdap_url].map(esc).join(","));
await fs.writeFile(".github/tmp/resultats-s4.csv",
  "\uFEFF" + header.map(esc).join(",") + "\n" + lignes.join("\n") + "\n", "utf8");
console.log("\n=== RESUME ===\n" + JSON.stringify(resume, null, 2));
