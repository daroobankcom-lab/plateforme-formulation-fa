#!/usr/bin/env node
// scripts/generer-pdf-encyclopedie.mjs — نسخۀ چاپی PDF صفحات دانشنامۀ تخصصی.
//
// برای هر فرمول و هر مادۀ اولیۀ منتشرشده، یک PDF فارسی (RTL) خودکفا می‌سازد:
//   فرمول   : سربرگ ← خلاصهٔ فنی ← جدول فاز‌ها ← رویۀ گام‌به‌گام ← کنترل‌ها ←
//              بخش‌های علمی ← مراجع
//   ماده    : سربرگ ← شناسنامهٔ INCI/CAS/EC ← خواص ← متن علمی ← نگرانی‌ها ←
//              بلوک CIR (متن‌به‌متن) ← امتیاز EWG ← مقررات ← سازگاری‌ها ← مراجع
//
// منبع داده مستقیم است : data/encyclopedie/*.json (منبع حقیقت در Git) —
// هیچ اطلاعات ساختگی وارد نمی‌شود.
//
// اجرا (روی سرور یا ماشین توسعه — مرورگر headless لازم است، در sandbox نیست):
//   node scripts/generer-pdf-encyclopedie.mjs formulation:sunscreen-oil-free-spf30 …
//   node scripts/generer-pdf-encyclopedie.mjs --tous
//   CHROME_EXECUTABLE_PATH=/…/chrome node …
//
// خروجی : content/encyclopedie/<type>/<slug>.pdf — سرو فقط از پشت دروازۀ
// /api/knowledge/download/[slug] (کوکی otp_dl) ; هرگز عمومی نیست.

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const DATA = path.join(ROOT, "data", "encyclopedie");
const SORTIE = path.join(ROOT, "content", "encyclopedie");

/* ------------------------------- فونت RTL ------------------------------- */
/* همان الگوی scripts/generer-pdf-formations.mjs : امبد کردن woff2 وزیرمتن. */
function fontFaceCss(weight) {
  const p = path.join(ROOT, "node_modules", "@fontsource", "vazirmatn", "files", `vazirmatn-arabic-${weight}-normal.woff2`);
  const b64 = fs.readFileSync(p).toString("base64");
  return `@font-face{font-family:"Vazirmatn";font-style:normal;font-weight:${weight};src:url(data:font/woff2;base64,${b64}) format("woff2");}`;
}

const CSS = `
${fontFaceCss(400)}
${fontFaceCss(700)}
body { font-family:"Vazirmatn", Tahoma, sans-serif; color:#101f1b; font-size:10.4pt; line-height:2.05; background:#fdfcf9; direction:rtl; }
h1 { font-size:16pt; margin:0 0 6px; line-height:1.6; }
h2 { font-size:12.5pt; margin:22px 0 8px; padding-bottom:4px; border-bottom:1.5px solid #2c6e63; color:#2c6e63; }
h3 { font-size:11pt; margin:14px 0 6px; }
p  { margin:0 0 10px; text-align:justify; }
.surtitre { font-size:9pt; color:#8a7a55; letter-spacing:.5px; margin-bottom:2px; }
.soustitre { font-size:11pt; color:#4a5a55; margin:0 0 12px; }
.meta { font-size:8.5pt; color:#6b7a75; }
.badge { display:inline-block; background:#eef3f1; border:1px solid #cfdad6; border-radius:6px; padding:2px 8px; font-size:8.6pt; margin-inline-start:4px; }
table { width:100%; border-collapse:collapse; font-size:9.4pt; margin:8px 0 14px; }
th { text-align:right; border-bottom:1.6px solid #2c6e63; padding:6px 8px; font-weight:700; }
td { border-bottom:.6px solid #d8dedb; padding:6px 8px; vertical-align:top; }
td.num { text-align:center; font-weight:700; }
blockquote { margin:10px 0; padding:10px 14px; background:#f2f4f3; border-inline-start:3px solid #2c6e63; font-size:8.6pt; direction:ltr; text-align:left; font-family:Tahoma, sans-serif; }
ol, ul { padding-right:20px; margin:0 0 12px; }
li { margin-bottom:6px; }
.kv { display:grid; grid-template-columns:130px 1fr; gap:6px 12px; font-size:9.6pt; }
.kv b { color:#2c6e63; }
.pied { margin-top:26px; border-top:1px solid #d8dedb; padding-top:8px; font-size:8pt; color:#6b7a75; }
@page { margin:16mm 14mm; }
`;

function pageHtml(titre, soustitre, badge, corps) {
  return `<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>${escapeHtml(titre)}</title><style>${CSS}</style></head>
<body>
<div class="surtitre">دانشنامۀ تخصصی زیبولوژی — مرجع علمی فرمولاسیون و مواد اولیه</div>
<h1>${escapeHtml(titre)}</h1>
<div class="soustitre">${escapeHtml(soustitre)}</div>
<div>${badge}</div>
${corps}
<div class="pied">zibology.ir — این سند پشت دروازۀ تأیید شمارهٔ موبایل (کد پیامکی) منتشر می‌شود و منبع آن data/encyclopedie در مخزن زیبولوژی است.</div>
</body></html>`;
}

const escapeHtml = (t) =>
  String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/* ------------------------------ فرمولاسیون ------------------------------ */
function htmlFormulation(f) {
  const phases = f.phases
    .map(
      (ph) => `
    <h3>${escapeHtml(ph.nom)}</h3>
    <p class="meta">${escapeHtml(ph.note)}</p>
    <table><thead><tr><th>ماده</th><th style="width:70px">درصد</th><th>نقش</th></tr></thead><tbody>
      ${ph.ingredients
        .map(
          (i) =>
            `<tr><td>${escapeHtml(i.nom)}</td><td class="num">${escapeHtml(i.pourcentage)}</td><td>${escapeHtml(i.role)}</td></tr>`,
        )
        .join("")}
    </tbody></table>`,
    )
    .join("");

  const procedure = `<ol>${f.procedure
    .map((e) => `<li><b>${escapeHtml(e.titre)}.</b> ${escapeHtml(e.description)}</li>`)
    .join("")}</ol>`;

  const controles = `<ul>${f.controles.map((c) => `<li>${escapeHtml(c)}</li>`).join("")}</ul>`;

  const sections = f.sections
    .map((s) => `<h2>${escapeHtml(s.titre)}</h2>${s.paragraphes.map((p) => `<p>${escapeHtml(p)}</p>`).join("")}`)
    .join("");

  const refs = `<h2>مراجع</h2><ol>${f.references
    .map((r) => `<li><b>${escapeHtml(r.source)}</b> — ${escapeHtml(r.titre)}${r.url ? ` (${r.url})` : ""}${r.annee ? ` (${r.annee})` : ""}</li>`)
    .join("")}</ol>`;

  const badge = `<span class="badge">نسخۀ ${f.revision.version}</span><span class="badge">${f.revision.statut === "revu" ? "بازبینی‌شده" : "پیش‌نویس"} · ${f.revision.derniereRevision}</span><span class="badge">${f.phases.length} فاز</span>`;

  return pageHtml(
    f.titre,
    f.sousTitre,
    badge,
    `<h2>خلاصۀ فنی</h2><p>${escapeHtml(f.resume)}</p>
     <h2>فاز‌بندی و درصد دقیق</h2>${phases}
     <h2>رویۀ ساخت گام‌به‌گام</h2>${procedure}
     <h2>کنترل‌های پذیرش و ثبات</h2>${controles}
     ${sections}
     ${refs}`,
  );
}

/* ------------------------------- مادهٔ اولیه ------------------------------- */
function htmlIngredient(m) {
  const identite = `
    <h2>شناسنامۀ ماده</h2>
    <div class="kv">
      <b>نام INCI</b><span dir="ltr" style="text-align:left">${escapeHtml(m.inci)}</span>
      <b>شمارهٔ CAS</b><span dir="ltr" style="text-align:left">${escapeHtml(m.cas)}</span>
      ${m.ec ? `<b>شمارهٔ EC</b><span dir="ltr" style="text-align:left">${escapeHtml(m.ec)}</span>` : ""}
      ${m.nomSystematique ? `<b>نام سیستماتیک</b><span dir="ltr" style="text-align:left;font-size:8.6pt">${escapeHtml(m.nomSystematique)}</span>` : ""}
      ${m.formule ? `<b>فرمول</b><span dir="ltr" style="text-align:left">${escapeHtml(m.formule)}${m.poidsMolaire ? ` — ${escapeHtml(m.poidsMolaire)}` : ""}</span>` : ""}
      <b>مترادف‌ها</b><span>${m.synonymes.map(escapeHtml).join(" · ")}</span>
      <b>نقش‌ها</b><span>${m.fonctions.map(escapeHtml).join(" · ")}</span>
    </div>`;

  const props =
    m.proprietes && Object.keys(m.proprietes).length
      ? `<h3>خواص کلیدی</h3><table><tbody>${Object.entries(m.proprietes)
          .map(([k, v]) => `<tr><th style="width:150px">${escapeHtml(k)}</th><td>${escapeHtml(v)}</td></tr>`)
          .join("")}</tbody></table>`
      : "";

  const sections = m.sections
    .map((s) => `<h2>${escapeHtml(s.titre)}</h2>${s.paragraphes.map((p) => `<p>${escapeHtml(p)}</p>`).join("")}`)
    .join("");

  const concerns = m.concerns?.length
    ? `<h2>نگرانی‌های ثبت‌شده (خطر ذاتی، جدا از ریسک مواجهه)</h2><ul>${m.concernesValid ?? m.concerns.map((c) => `<li>${escapeHtml(c)}</li>`).join("")}</ul>`
    : "";

  const cir = `<h2>نتیجه‌گیری CIR (متن‌به‌متن)</h2>
    <p class="meta">وضعیت : ${m.cir.statut === "revu" ? "بررسی‌شده" : "بررسی‌نشده توسط CIR"}${m.cir.date ? ` · مرتبط با سند ${escapeHtml(m.cir.date)}` : ""}</p>
    <blockquote>${escapeHtml(m.cir.conclusion ?? "")}</blockquote>
    ${m.cir.url ? `<p class="meta">سند اصلی : ${escapeHtml(m.cir.url)}</p>` : ""}`;

  const ewg = m.ewg?.score
    ? `<h2>امتیاز EWG (پایگاه Skin Deep)</h2><p>امتیاز ${escapeHtml(m.ewg.score)} از ۱۰ — آخرین راستی‌آزمایی : ${escapeHtml(m.ewg.derniereVerification ?? m.revision.derniereRevision)}${m.ewg.url ? ` · ${escapeHtml(m.ewg.url)}` : ""}</p>`
    : `<h2>امتیاز EWG</h2><p>بدون امتیاز — تأیید مستقل از پایگاه EWG هنوز انجام نشده است.</p>`;

  const regl =
    m.reglementation && Object.keys(m.reglementation).length
      ? `<h2>وضعیت مقرراتی</h2><div class="kv">${Object.entries(m.reglementation)
          .map(([k, v]) => `<b>${escapeHtml(k)}</b><span>${escapeHtml(v)}</span>`)
          .join("")}</div>`
      : "";

  const comp = m.compatibilite?.length
    ? `<h2>سازگاری‌ها و نکات فرایندی</h2><ul>${m.compatibilite.map((c) => `<li>${escapeHtml(c)}</li>`).join("")}</ul>`
    : "";

  const refs = `<h2>مراجع</h2><ol>${m.references
    .map((r) => `<li><b>${escapeHtml(r.source)}</b> — ${escapeHtml(r.titre)}${r.url ? ` (${r.url})` : ""}${r.annee ? ` (${r.annee})` : ""}</li>`)
    .join("")}</ol>`;

  const badge = `<span class="badge">نسخۀ ${m.revision.version}</span><span class="badge">${m.revision.statut === "revu" ? "بازبینی‌شده" : "پیش‌نویس"} · ${m.revision.derniereRevision}</span>`;

  return pageHtml(
    `${m.inci} — شناسنامۀ مادۀ اولیه`,
    m.seo.description,
    badge,
    `${identite}${props}${sections}${concerns}${cir}${ewg}${regl}${comp}${refs}`,
  );
}

/* --------------------------------- اجرا --------------------------------- */
const formulations = JSON.parse(fs.readFileSync(path.join(DATA, "formulations.json"), "utf8"));
const ingredients = JSON.parse(fs.readFileSync(path.join(DATA, "ingredients.json"), "utf8"));
const tous = [
  ...formulations.filter((f) => f.publie).map((f) => ({ type: "formulation", slug: f.slug, doc: f })),
  ...ingredients.filter((i) => i.publie).map((i) => ({ type: "ingredient", slug: i.slug, doc: i })),
];

const args = process.argv.slice(2);
const tousMode = args.includes("--tous");
const demandes = args.filter((a) => !a.startsWith("--"));

const cibles = tousMode
  ? tous
  : demandes
      .map((d) => {
        const sep = d.indexOf(":");
        const type = sep > 0 ? d.slice(0, sep) : null;
        const slug = sep > 0 ? d.slice(sep + 1) : d;
        const hit = tous.find((t) => t.slug === slug && (!type || t.type === type));
        return hit ?? null;
      })
      .filter(Boolean);

if (cibles.length === 0) {
  console.error("استفاده : node scripts/generer-pdf-encyclopedie.mjs <type:slug> … | --tous");
  console.error(`  موجود : ${tous.map((t) => `${t.type}:${t.slug}`).join(" · ")}`);
  process.exit(1);
}

const executablePath = process.env.CHROME_EXECUTABLE_PATH || undefined;
const puppeteer = (await import("puppeteer")).default;
const browser = await puppeteer.launch({
  executablePath,
  headless: "shell",
  args: ["--no-sandbox", "--disable-dev-shm-usage", "--font-render-hinting=none"],
});

let echecs = 0;
try {
  for (const c of cibles) {
    process.stdout.write(`• ${c.type}:${c.slug} … `);
    try {
      const html = c.type === "formulation" ? htmlFormulation(c.doc) : htmlIngredient(c.doc);
      const page = await browser.newPage();
      await page.setContent(html, { waitUntil: "load" });
      const dir = path.join(SORTIE, c.type);
      fs.mkdirSync(dir, { recursive: true });
      const fichier = path.join(dir, `${c.slug}.pdf`);
      await page.pdf({ path: fichier, format: "A4", printBackground: true });
      await page.close();
      console.log(`✅ ${(fs.statSync(fichier).size / 1024).toFixed(0)} کیلوبایت`);
    } catch (e) {
      echecs += 1;
      console.error(`❌ ${e instanceof Error ? e.message : e}`);
    }
  }
} finally {
  await browser.close();
}

if (echecs > 0) {
  console.error(`\n${echecs} PDF با خطا مواجه شد.`);
  process.exit(1);
}
console.log(`\n${cibles.length} PDF ساخته شد → content/encyclopedie/ (سرو فقط پشت دروازۀ OTP)`);
