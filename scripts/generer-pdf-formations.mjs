#!/usr/bin/env node
// scripts/generer-pdf-formations.mjs — دفترچهٔ آموزشی PDF برای دوره‌های آنلاین
//
// برای هر دورهٔ آنلاین یک PDF حرفه‌ای فارسی (RTL) می‌سازد:
//   جلد + معرفی + اهداف + مبانی علمی + مواد اولیه + مسیر ساخت +
//   عیب‌یابی + کنترل کیفیت + اطلاعات عملی + مدرس + منابع مکمل + تماس
//
// همهٔ محتوا از دادهٔ واقعی دوره (lib/formations-en-ligne) و کتابخانه‌های
// سایت (books.json / articles.json / courses.json / lib/ateliers.ts /
// lib/contact-info.ts) خوانده می‌شود — هیچ اطلاعاتی ساخته نمی‌شود.
//
// اجرا:
//   node scripts/generer-pdf-formations.mjs <slug1> <slug2> …   # دوره‌های مشخص
//   node scripts/generer-pdf-formations.mjs --tous              # هر ۲۰ دوره
//   CHROME_EXECUTABLE_PATH=/…/chrome node …                     # مرورگر سفارشی
//   SITE_URL=https://example.com node …                         # دامنهٔ پیوندها
//
// خروجی: content/gratuit/dossier-<slug>.pdf + ثبت خودکار مدخل در
// data/ressources-gratuites.json (فقط دانلود پس از تأیید شماره با OTP).
// در صورت خطا در تولید هر PDF، اسکریپت با کد ۱ خارج می‌شود.

import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const SORTIE_DIR = path.join(ROOT, "content", "gratuit");
const RESSOURCES_JSON = path.join(ROOT, "data", "ressources-gratuites.json");
const SITE_URL = (process.env.SITE_URL || process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3000").replace(/\/$/, "");

/* ------------------------- کامپایل دادهٔ TS در حافظه ------------------------- */
/* الگوی scripts/tests-auth.mjs: دادهٔ دوره‌ها TS است؛ با transpileModule به CJS
   در پوشهٔ موقت کامپایل و require می‌شود (بدون نیاز به اجرای next). */
function compilerTs() {
  const ts = require("typescript");
  const tmp = fs.mkdtempSync("/tmp/formations-ts-");
  const fichiers = [
    "lib/formations-en-ligne/types.ts",
    "lib/formations-en-ligne/data-1.ts",
    "lib/formations-en-ligne/data-2.ts",
    "lib/formations-en-ligne/data-3.ts",
    "lib/formations-en-ligne/data-4.ts",
    "lib/formations-en-ligne/index.ts",
    "lib/ateliers.ts",
    "lib/contact-info.ts",
  ];
  for (const rel of fichiers) {
    const source = fs.readFileSync(path.join(ROOT, rel), "utf8");
    const { outputText } = ts.transpileModule(source, {
      compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 },
      fileName: rel,
    });
    const dest = path.join(tmp, rel);
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.writeFileSync(dest.replace(/\.ts$/, ".js"), outputText);
  }
  return tmp;
}

/* ------------------------------- داده‌ها ------------------------------- */

const TMP = compilerTs();
const { FORMATIONS_EN_LIGNE, BASE_FORMATIONS_EN_LIGNE, formationsSimilaires } = require(path.join(TMP, "lib/formations-en-ligne/index.js"));
const { ATELIERS } = require(path.join(TMP, "lib/ateliers.js"));
const { CONTACT } = require(path.join(TMP, "lib/contact-info.js"));
const LIVRES = JSON.parse(fs.readFileSync(path.join(ROOT, "data/books.json"), "utf8"));
const ARTICLES = JSON.parse(fs.readFileSync(path.join(ROOT, "data/articles.json"), "utf8"));
const COURS = JSON.parse(fs.readFileSync(path.join(ROOT, "data/courses.json"), "utf8"));

/* کتاب‌ها/مقالات/دوره‌های ویدیویی مکملِ انتخاب‌شده برای هر دوره (دستی، بر اساس
   ارتباط واقعی موضوعی). کتاب‌ها و مقالاتِ هر دوره از خود دادهٔ دوره می‌آیند. */
const COMPLEMENTS = {
  "online-cream-and-emulsion-formulation": {
    cours: ["emulsions-fondamentales-hipe-texture", "epaississants-gommes-rheologie", "emollients-esters-huiles-etalement"],
    ateliers: ["فرمولاسیون کرم و امولسیون", "نگهداری و پایداری محصولات آرایشی و بهداشتی"],
  },
  "online-sunscreen-spf-formulation": {
    cours: ["photoprotection-minerale-solaire-spf", "evaluation-performance-soins-peau-humaine", "peeling-chimique-exfoliation-regenerante"],
    ateliers: ["فرمولاسیون کرم ضدآفتاب و محصولات محافظت در برابر آفتاب"],
  },
  "online-lotion-formulation": {
    cours: ["emulsions-fondamentales-hipe-texture", "epaississants-gommes-rheologie", "astringents-lotions-toniques-reequilibrantes"],
    ateliers: ["فرمولاسیون کرم و امولسیون"],
  },
};

/* ------------------------------- ابزارها ------------------------------- */

const fa = (n) => new Intl.NumberFormat("fa-IR").format(n);
const echapper = (v) => String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

function lireLivre(slug) {
  const l = LIVRES.find((x) => x.slug === slug);
  return l ? { titre: l.titre, url: `${SITE_URL}/books/${l.urlSlug || l.slug}` } : null;
}
function lireArticle(slug) {
  const a = ARTICLES.find((x) => x.slug === slug && x.publie !== false);
  return a ? { titre: a.titre, url: `${SITE_URL}/blog/${a.slug}` } : null;
}
function lireCours(slug) {
  const c = COURS.find((x) => x.slug === slug);
  return c ? { titre: c.titre, url: `${SITE_URL}/video-cosmetic-formulation-courses/${c.urlSlug || c.slug}` } : null;
}
function lireAtelier(titre) {
  const i = ATELIERS.findIndex((a) => a.titre === titre);
  return i >= 0 ? { titre, url: `${SITE_URL}/in-person-cosmetic-formulation-workshops` } : null;
}

/* --------------------------- قلم فارسی (base64) --------------------------- */

function loadFontFace(weight) {
  const p = path.join(ROOT, "node_modules", "@fontsource", "vazirmatn", "files", `vazirmatn-arabic-${weight}-normal.woff2`);
  if (!fs.existsSync(p)) return "";
  const font = fs.readFileSync(p).toString("base64");
  return `@font-face{font-family:"Vazirmatn";font-style:normal;font-weight:${weight};src:url(data:font/woff2;base64,${font}) format("woff2");}`;
}
const FONTS_CSS = [400, 500, 700, 900].map(loadFontFace).filter(Boolean).join("\n");

/* ------------------------------ قالب HTML ------------------------------ */

function lien(label, url, note) {
  return `<p class="lien"><a href="${echapper(url)}">${echapper(label)}</a>${note ? `<span class="lien__note"> — ${echapper(note)}</span>` : ""}</p>`;
}

function htmlFormation(f) {
  const complements = COMPLEMENTS[f.slug] || {};
  const livres = (f.livres || []).map(lireLivre).filter(Boolean);
  const articles = (f.articles || []).map(lireArticle).filter(Boolean);
  const cours = (complements.cours || []).map(lireCours).filter(Boolean);
  const ateliers = (complements.ateliers || []).map(lireAtelier).filter(Boolean);
  const similaires = formationsSimilaires(f.slug, 2).map((s) => ({
    titre: s.titre,
    url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${s.slug}`,
  }));
  const urlFormation = `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${f.slug}`;

  const section = (num, titre, contenu) => `
    <section class="bloc">
      <h2><span class="bloc__num">${fa(num)}</span>${echapper(titre)}</h2>
      ${contenu}
    </section>`;

  const para = (t) => `<p>${echapper(t)}</p>`;
  const puces = (items) => `<ul class="puces">${items.map((i) => `<li>${echapper(i)}</li>`).join("")}</ul>`;

  return `<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>${echapper(f.titre)}</title>
<style>
${FONTS_CSS}
@page { size: A4; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "Vazirmatn", Tahoma, sans-serif; color: #101f1b; font-size: 10.6pt; line-height: 2.05; background: #fdfcf9; }
a { color: #1d5648; text-decoration: none; border-bottom: 1px solid #e3b164; }
a:hover { color: #b97f1a; }

/* ---------- جلد ---------- */
.couverture { background: linear-gradient(160deg, #102f28, #071512); color: #fff; border-radius: 18px; padding: 46px 42px 38px; position: relative; overflow: hidden; }
.couverture::after { content: ""; position: absolute; inset-inline: 0; top: 0; height: 6px; background: linear-gradient(90deg, #e3b164, #d99a2b, #e3b164); }
.couverture__marque { display: flex; align-items: center; gap: 12px; }
.couverture__mark { width: 52px; height: 52px; border-radius: 14px; background: linear-gradient(160deg, #e3b164, #b97f1a); color: #071512; display: grid; place-items: center; font-weight: 900; font-size: 1.7rem; }
.couverture__site { font-weight: 800; font-size: 1.15rem; }
.couverture__tag { color: #9db3a7; font-size: 0.72rem; }
.couverture__badge { display: inline-block; margin-top: 34px; background: rgba(227,177,100,.16); border: 1px solid rgba(227,177,100,.5); color: #ecd19b; border-radius: 999px; padding: 3px 14px; font-size: 0.8rem; font-weight: 700; }
.couverture h1 { margin-top: 14px; font-size: 1.75rem; font-weight: 900; line-height: 1.75; }
.couverture__sous { margin-top: 10px; color: #c9d6cc; font-size: 0.95rem; line-height: 1.95; max-width: 46ch; }
.couverture__meta { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 26px; }
.couverture__meta span { background: rgba(242,239,228,.08); border: 1px solid rgba(242,239,228,.18); border-radius: 10px; padding: 6px 14px; font-size: 0.8rem; color: #f2efe4; }
.couverture__pied { margin-top: 34px; padding-top: 16px; border-top: 1px solid rgba(242,239,228,.15); display: flex; justify-content: space-between; align-items: center; color: #9db3a7; font-size: 0.78rem; }
.couverture__pied a { color: #ecd19b; border-bottom: none; }

/* ---------- بدنه ---------- */
.bloc { margin-top: 26px; }
.bloc > h2 { display: flex; align-items: center; gap: 10px; font-size: 1.18rem; font-weight: 800; color: #0b1f1a; border-bottom: 2px solid #e4dece; padding-bottom: 8px; margin-bottom: 14px; }
.bloc__num { background: linear-gradient(160deg, #e3b164, #b97f1a); color: #071512; border-radius: 9px; min-width: 34px; height: 34px; display: inline-grid; place-items: center; font-size: 0.9rem; font-weight: 800; }
.bloc p { margin-bottom: 8px; text-align: justify; }
.puces { margin: 6px 18px 10px 0; }
.puces li { margin-bottom: 5px; list-style: none; position: relative; padding-inline-start: 16px; }
.puces li::before { content: "◂"; color: #d99a2b; position: absolute; inset-inline-start: 0; font-size: 0.8em; }

.grille2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 18px; }
.carte { background: #fff; border: 1px solid #e4dece; border-radius: 12px; padding: 12px 16px; }
.carte h3 { font-size: 0.98rem; color: #17453a; margin-bottom: 4px; }
.carte p { margin: 0; font-size: 0.9rem; color: #56655d; line-height: 1.9; }

table { width: 100%; border-collapse: collapse; margin-top: 6px; }
th { background: #17453a; color: #fff; font-weight: 700; font-size: 0.88rem; padding: 8px 12px; text-align: right; }
td { border: 1px solid #e4dece; padding: 7px 12px; font-size: 0.9rem; vertical-align: top; line-height: 1.9; }
tr:nth-child(even) td { background: #f9f7f2; }

.encadre { background: #faf0da; border: 1px solid #ecd19b; border-radius: 12px; padding: 12px 18px; margin-top: 10px; }
.encadre strong { color: #8a5a12; }

.etape { display: flex; gap: 12px; margin-bottom: 10px; }
.etape__n { flex: none; width: 30px; height: 30px; border-radius: 50%; background: #e9f0ec; color: #17453a; border: 1px solid #93ae9f; display: grid; place-items: center; font-weight: 800; font-size: 0.85rem; margin-top: 4px; }
.etape div h3 { font-size: 0.98rem; color: #0b1f1a; }
.etape div p { margin: 2px 0 0; font-size: 0.9rem; color: #56655d; }

.probleme { border-inline-start: 4px solid #a03024; }
.solution { border-inline-start: 4px solid #2a6b57; }

.liens { margin-top: 6px; }
.lien { margin-bottom: 4px; font-size: 0.92rem; }
.lien a { font-weight: 700; }
.lien__note { color: #56655d; font-size: 0.82rem; }

.contact-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 18px; margin-top: 6px; }
.contact-grid p { margin: 0; font-size: 0.92rem; }

.pied-page { margin-top: 30px; border-top: 2px solid #e4dece; padding-top: 12px; color: #7c8a82; font-size: 0.78rem; display: flex; justify-content: space-between; }
</style></head>
<body>

<!-- جلد -->
<div class="couverture">
  <div class="couverture__marque">
    <span class="couverture__mark">ک</span>
    <div>
      <div class="couverture__site">کاسمتیک‌پرو</div>
      <div class="couverture__tag">آموزش فرمولاسیون آرایشی و بهداشتی</div>
    </div>
  </div>
  <span class="couverture__badge">${echapper(f.famille)} · دورهٔ آنلاین</span>
  <h1>${echapper(f.titre)}</h1>
  <p class="couverture__sous">${echapper(f.sousTitre)}</p>
  <div class="couverture__meta">
    <span>سطح: ${echapper(f.niveau)}</span>
    <span>مدت: ${fa(f.dureeHeures)} ساعت آموزش</span>
    <span>${fa(f.seances)} جلسه</span>
    <span>کاملاً آنلاین</span>
  </div>
  <div class="couverture__pied">
    <span>دفترچهٔ آموزشی دوره — برنامهٔ کامل</span>
    <a href="${echapper(urlFormation)}">${echapper(SITE_URL.replace(/^https?:\/\//, ""))}</a>
  </div>
</div>

${section(1, "معرفی دوره", `
  ${f.presentation.map(para).join("")}
  <div class="encadre"><strong>خلاصه:</strong> ${echapper(f.resume)}</div>
  <h3 style="margin:14px 0 6px;font-size:1rem;color:#17453a;">محورهای اصلی دوره</h3>
  ${puces(f.axes)}
`)}

${section(2, "اهداف آموزشی و مهارت‌های پایانی", `
  <h3 style="margin-bottom:6px;font-size:1rem;color:#17453a;">در پایان دوره می‌توانید:</h3>
  ${puces(f.objectifs)}
  <h3 style="margin:14px 0 6px;font-size:1rem;color:#17453a;">مهارت‌های قابل استناد</h3>
  ${puces(f.competences)}
`)}

${section(3, "مبانی علمی و گالنیک", `
  ${f.principes.map(para).join("")}
  <h3 style="margin:12px 0 6px;font-size:1rem;color:#17453a;">مفاهیم پایه</h3>
  ${puces(f.fondamentaux)}
`)}

${section(4, "مواد اولیه شاخص و نقش آن‌ها", `
  <table>
    <thead><tr><th style="width:42%">مادهٔ اولیه</th><th>نقش در فرمول</th></tr></thead>
    <tbody>${f.matieres.map((m) => `<tr><td><strong>${echapper(m.nom)}</strong></td><td>${echapper(m.role)}</td></tr>`).join("")}</tbody>
  </table>
  <h3 style="margin:14px 0 6px;font-size:1rem;color:#17453a;">پارامترهای کنترلی فرایند</h3>
  ${puces(f.parametres)}
`)}

${section(5, "مسیر ساخت، گام‌به‌گام", `
  ${f.etapes.map((e, i) => `
    <div class="etape">
      <span class="etape__n">${fa(i + 1)}</span>
      <div><h3>${echapper(e.titre)}</h3><p>${echapper(e.texte)}</p></div>
    </div>`).join("")}
`)}

${section(6, "عیب‌یابی مشکلات رایج", `
  <div class="grille2">
    ${f.difficultes.map((d) => `
      <div class="carte probleme"><h3>مشکل: ${echapper(d.probleme)}</h3></div>
      <div class="carte solution"><h3>راه‌حل:</h3><p>${echapper(d.solution)}</p></div>`).join("")}
  </div>
`)}

${section(7, "کنترل کیفیت، پایداری و ارزیابی", puces(f.qualite))}

${section(8, "اطلاعات عملی دوره", `
  <table>
    <tbody>
      <tr><td style="width:32%"><strong>خانوادهٔ دوره</strong></td><td>${echapper(f.famille)}</td></tr>
      <tr><td><strong>سطح</strong></td><td>${echapper(f.niveau)}</td></tr>
      <tr><td><strong>مدت آموزش</strong></td><td>${fa(f.dureeHeures)} ساعت — ${fa(f.seances)} جلسه</td></tr>
      <tr><td><strong>نحوهٔ برگزاری</strong></td><td>کاملاً آنلاین و زنده</td></tr>
      <tr><td><strong>شهریه</strong></td><td>${fa(f.prix)} تومان</td></tr>
      <tr><td><strong>صفحهٔ ثبت‌نام</strong></td><td><a href="${echapper(urlFormation)}">${echapper(urlFormation)}</a></td></tr>
    </tbody>
  </table>
`)}

${section(9, "مدرس دوره", `
  <h3 style="margin-bottom:4px;font-size:1.05rem;color:#0b1f1a;">دکتر آریا مرادخانی</h3>
  <p style="color:#56655d;">داروساز، متخصص فرمولاسیون آرایشی و بهداشتی — مدرس تمام دوره‌های آنلاین این بخش</p>
  <p>تمام دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی این بخش توسط دکتر آریا مرادخانی تدریس می‌شود؛ داروسازی که مسیر حرفه‌ای خود را از داروسازی آغاز کرد و به فرمولاسیون محصولات مراقبتی رسید. همین پیشینه باعث می‌شود آموزش او بر پایهٔ داده، محاسبه و اندازه‌گیری بنا شود، نه بر توصیه‌های عمومی.</p>
  <p>تمرکز حرفه‌ای او طراحی، توسعه و بهینه‌سازی فرمولاسیون‌های آرایشی و بهداشتی است؛ از امولسیون‌ها و محصولات شوینده تا سرم‌ها، ضدآفتاب‌ها، محصولات مو و سامانه‌های نگهدارنده.</p>
  ${puces([
    "دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران",
    "تخصص در فرمولاسیون محصولات آرایشی و بهداشتی",
    "تجربه در توسعه و بهینه‌سازی فرمولاسیون پوست، مو و شوینده",
    "طراحی و تدریس دوره‌های آنلاین فرمولاسیون و کنترل کیفیت",
    "پاسخ به پرسش‌های فنی شرکت‌کنندگان در طول هر دوره",
  ])}
`)}

${section(10, "منابع و دوره‌های مکمل", `
  ${livres.length ? `<h3 style="margin-bottom:6px;font-size:1rem;color:#17453a;">کتاب‌های مرتبط</h3><div class="liens">${livres.map((l) => lien(l.titre, l.url, "کتاب PDF")).join("")}</div>` : ""}
  ${articles.length ? `<h3 style="margin:12px 0 6px;font-size:1rem;color:#17453a;">مقالات پیشنهادی</h3><div class="liens">${articles.map((a) => lien(a.titre, a.url, "وبلاگ")).join("")}</div>` : ""}
  ${cours.length ? `<h3 style="margin:12px 0 6px;font-size:1rem;color:#17453a;">دوره‌های ویدیویی مرتبط</h3><div class="liens">${cours.map((c) => lien(c.titre, c.url, "دورهٔ ویدیویی")).join("")}</div>` : ""}
  ${ateliers.length ? `<h3 style="margin:12px 0 6px;font-size:1rem;color:#17453a;">کارگاه‌های حضوری مرتبط</h3><div class="liens">${ateliers.map((a) => lien(a.titre, a.url, "کارگاه حضوری")).join("")}</div>` : ""}
  ${similaires.length ? `<h3 style="margin:12px 0 6px;font-size:1rem;color:#17453a;">دوره‌های آنلاین مشابه</h3><div class="liens">${similaires.map((s) => lien(s.titre, s.url, "دورهٔ آنلاین")).join("")}</div>` : ""}
`)}

${section(11, "تماس و مشاوره", `
  <p>برای مشاورهٔ انتخاب دوره، پرسش‌های فنی یا همکاری آموزشی، از راه‌های زیر با ما در ارتباط باشید:</p>
  <div class="contact-grid">
    <p>☎ دفتر: <a href="tel:${echapper(CONTACT.bureau.tel)}">${echapper(CONTACT.bureau.affichage)}</a></p>
    <p>📱 موبایل: <a href="tel:${echapper(CONTACT.mobiles[0].tel)}">${echapper(CONTACT.mobiles[0].affichage)}</a></p>
    <p>💬 واتس‌اپ: <a href="${echapper(CONTACT.whatsapp.url)}">گفتگو در واتس‌اپ</a></p>
    <p>✈ تلگرام: <a href="${echapper(CONTACT.telegram.url)}">${echapper(CONTACT.telegram.handle)}</a></p>
    <p>🌐 فرم تماس: <a href="${SITE_URL}/contact">${echapper(SITE_URL)}/contact</a></p>
    <p>📍 ${echapper(CONTACT.adresse.ligne1)}، ${echapper(CONTACT.adresse.ligne2)}</p>
  </div>
`)}

<div class="pied-page">
  <span>کاسمتیک‌پرو — آموزش فرمولاسیون آرایشی و بهداشتی</span>
  <a href="${echapper(SITE_URL)}">${echapper(SITE_URL)}</a>
</div>

</body></html>`;
}

/* ------------------------- ثبت مدخل منبع رایگان ------------------------- */

function enregistrerRessource(f, fichierRelatif) {
  let liste = [];
  try {
    liste = JSON.parse(fs.readFileSync(RESSOURCES_JSON, "utf8"));
    if (!Array.isArray(liste)) liste = [];
  } catch { liste = []; }
  const slug = `dossier-${f.slug}`;
  const entree = {
    slug,
    titre: `دفترچهٔ آموزشی دوره: ${f.titre}`,
    description: f.resume,
    fichier: fichierRelatif,
    publie: true,
  };
  const i = liste.findIndex((r) => r && r.slug === slug);
  if (i >= 0) liste[i] = entree;
  else liste.push(entree);
  fs.writeFileSync(RESSOURCES_JSON, JSON.stringify(liste, null, 2) + "\n", "utf8");
}

/* ------------------------------ تولید PDF ------------------------------ */

async function generer(browser, f) {
  const html = htmlFormation(f);
  const page = await browser.newPage();
  try {
    await page.setContent(html, { waitUntil: "load" });
    const fichier = `dossier-${f.slug}.pdf`;
    const sortie = path.join(SORTIE_DIR, fichier);
    fs.mkdirSync(SORTIE_DIR, { recursive: true });
    await page.pdf({
      path: sortie,
      format: "A4",
      printBackground: true,
      displayHeaderFooter: true,
      headerTemplate: "<div></div>",
      footerTemplate: `<div style="font-size:7.5px;width:100%;text-align:center;color:#7c8a82;font-family:Tahoma,sans-serif;">${echapper(SITE_URL)} · <span class="pageNumber"></span>/<span class="totalPages"></span></div>`,
      margin: { top: "11mm", bottom: "15mm", left: "11mm", right: "11mm" },
    });
    const octets = fs.statSync(sortie).size;
    const nbPages = (fs.readFileSync(sortie).toString("latin1").match(/\/Type[\s]*\/Page[^s]/g) || []).length;
    enregistrerRessource(f, fichier);
    return { slug: f.slug, ok: true, pages: nbPages, octets };
  } finally {
    await page.close();
  }
}

/* --------------------------------- اجرا --------------------------------- */

const args = process.argv.slice(2);
const tous = args.includes("--tous");
const slugsDemandes = args.filter((a) => !a.startsWith("--"));
const cibles = tous
  ? FORMATIONS_EN_LIGNE
  : FORMATIONS_EN_LIGNE.filter((f) => slugsDemandes.includes(f.slug));

if (cibles.length === 0) {
  console.error("استفاده: node scripts/generer-pdf-formations.mjs <slug…> | --tous");
  console.error("دوره‌های موجود:\n" + FORMATIONS_EN_LIGNE.map((f) => `  ${f.slug}`).join("\n"));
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
  for (const f of cibles) {
    process.stdout.write(`• ${f.slug} … `);
    try {
      const r = await generer(browser, f);
      console.log(`✅ ${r.pages} صفحه، ${(r.octets / 1024).toFixed(0)} کیلوبایت`);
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
console.log(`\n${cibles.length} دفترچهٔ آموزشی ساخته شد → content/gratuit/ (ثبت خودکار در data/ressources-gratuites.json)`);
