#!/usr/bin/env node
// scripts/generer-pdf-formations.mjs — دفترچهٔ آموزشی PDF برای دوره‌های آنلاین
//
// برای هر دورهٔ آنلاین یک PDF حرفه‌ای فارسی (RTL) می‌سازد:
//   جلد + معرفی + اهداف + مبانی علمی + مواد اولیه + مسیر ساخت +
//   عیب‌یابی + کنترل کیفیت + اطلاعات عملی + مدرس (با عکس) +
//   منابع مکمل (کارت‌های تصویری با جلد واقعی کتاب‌ها و تصویر دوره‌ها) + تماس
//
// همهٔ محتوا از دادهٔ واقعی دوره (lib/formations-en-ligne) و کتابخانه‌های
// سایت خوانده می‌شود — هیچ اطلاعاتی ساخته نمی‌شود:
//   - عکس مدرس: public/images/formations-en-ligne/dr-aria-moradkhani.jpg
//   - جلد واقعی کتاب‌ها: content/livres/<slug>/images/couverture/
//     (کتاب‌های بدون فایل جلد، کارت جلد طرح‌دار به سبک سایت می‌گیرند)
//   - تصویر دوره‌های ویدیویی: lib/cours-images.ts (وب‌پی + جایگزین jpg)
//   - تصویر مقالات: data/articles.json → public/images/blog/posts/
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
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const SORTIE_DIR = path.join(ROOT, "content", "gratuit");
const RESSOURCES_JSON = path.join(ROOT, "data", "ressources-gratuites.json");
const SITE_URL = (process.env.SITE_URL || process.env.NEXT_PUBLIC_SITE_URL || "https://zibology.ir").replace(/\/$/, "");
/* Logotype « زیبولوژی » — mot central du logo référence 9 (ivoire/alpha). */
const LOGO_BRAND = fs.readFileSync(path.join(ROOT, "public", "images", "brand", "zibology-logo-header.png")).toString("base64");
const LOGO_IMG = `data:image/png;base64,${LOGO_BRAND}`;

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
    "lib/cours-images.ts",
  ];  for (const rel of fichiers) {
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
const { visuelCours } = require(path.join(TMP, "lib/cours-images.js"));
const LIVRES = JSON.parse(fs.readFileSync(path.join(ROOT, "data/books.json"), "utf8"));
const ARTICLES = JSON.parse(fs.readFileSync(path.join(ROOT, "data/articles.json"), "utf8"));
const COURS = JSON.parse(fs.readFileSync(path.join(ROOT, "data/courses.json"), "utf8"));
/* Contenu éditorial détaillé par cours vidéo (data/cours-contenu.json) :
   pourquoi, pourQui, points, pratique, resultat, modules, erreurs, faq… */
const CONTENUS_VIDEO = JSON.parse(fs.readFileSync(path.join(ROOT, "data/cours-contenu.json"), "utf8"));

/* Équipement de laboratoire attendu, par pôle — recopié de lib/cours-contenu.ts
   (EQUIPEMENT) pour éviter d'importer le module TS avec ses alias «@/». */
const EQUIPEMENT_POLE = {
  "قطب ۱": "ترازوی ۰٫۰۱ گرم، بشر و همزن مغناطیسی، pH متر کالیبره و دفتر ثبت آزمون‌ها",
  "قطب ۲": "همزن برشی یا هوموژنایزر آزمایشگاهی، ترازوی ۰٫۰۱ گرم، دماسنج و ظرف‌های جداگانهٔ فاز آبی و روغنی",
  "قطب ۳": "pH متر با دقت ۰٫۰۱، ترازوی ۰٫۰۰۱ گرم برای مواد فعال، حمام آب و پوشش محافظ برای مواد حساس به نور",
  "قطب ۴": "ویسکوزیمتر یا روش جایگزین سنجش ویسکوزیته، ترازوی ۰٫۰۱ گرم، pH متر، شانهٔ استاندارد و تار موی مرجع",
  "قطب ۵": "ترازوی ۰٫۱ گرم، دماسنج، قالب سیلیکونی، دستکش و عینک محافظ و pH متر برای آزمون محصول نهایی",
  "قطب ۶": "کرنئومتر یا پروتکل جایگزین سنجش رطوبت، ترازوی دقیق، فرم‌های ارزیابی حسی و پرسشنامهٔ مصرف‌کننده",
};
function equipementDuCours(cours, contenu) {
  if (contenu?.equipement) return contenu.equipement;
  const cle = Object.keys(EQUIPEMENT_POLE).find((k) => cours.pole.startsWith(k));
  return cle ? EQUIPEMENT_POLE[cle] : "ترازوی آزمایشگاهی، بشر و همزن، pH متر کالیبره و دفتر ثبت آزمون‌ها";
}

/* دوره‌های ویدیویی و کارگاه‌های حضوری مکملِ هر دوره — انتخاب دستی بر اساس
   ارتباط واقعی موضوعی (کتاب‌ها و مقالات هر دوره از خود دادهٔ دوره می‌آیند). */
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
  "online-serum-formulation": {
    cours: ["humectants-hydratation-cutanee", "proteines-peptides-soin-cutane-capillaire", "silicones-soins-peau-strategies"],
    ateliers: ["فرمولاسیون سرم و محصولات مراقبت صورت"],
  },
  "online-shampoo-formulation": {
    cours: ["shampoings-liquides-tensioactifs-mousse", "mousses-galeniques-systemes-moussants", "biologie-structure-fibre-capillaire"],
    ateliers: ["فرمولاسیون شامپو و محصولات شوینده"],
  },
  "online-conditioner-and-hair-mask-formulation": {
    cours: ["conditionneurs-cationiques-apres-shampoings", "biologie-structure-fibre-capillaire", "evaluation-performance-soins-capillaires"],
    ateliers: ["فرمولاسیون نرم‌کننده و ماسک مو"],
  },
  "online-anti-aging-formulation": {
    cours: ["retinoides-bakuchiol-anti-age", "hydroxy-acides-aha-bha-pha", "proteines-peptides-soin-cutane-capillaire"],
    ateliers: ["فرمولاسیون سرم و محصولات مراقبت صورت"],
  },
  "online-skin-brightening-formulation": {
    cours: ["depigmentation-eclaircissant-anti-taches", "hydroxy-acides-aha-bha-pha", "peeling-chimique-exfoliation-regenerante"],
    ateliers: ["فرمولاسیون سرم و محصولات مراقبت صورت"],
  },
  "online-gel-formulation": {
    cours: ["epaississants-gommes-rheologie", "masques-visage-argiles-gels-actifs", "astringents-lotions-toniques-reequilibrantes"],
    ateliers: ["فرمولاسیون ژل و محصولات پلیمری"],
  },
  "online-facial-cleanser-formulation": {
    cours: ["nettoyants-cutanes-emulsions-demaquillantes", "shampoings-liquides-tensioactifs-mousse", "mousses-galeniques-systemes-moussants"],
    ateliers: ["فرمولاسیون شامپو و محصولات شوینده"],
  },
  "online-color-cosmetics-formulation": {
    cours: ["emollients-esters-huiles-etalement", "nettoyants-cutanes-emulsions-demaquillantes"],
    ateliers: ["فرمولاسیون محصولات آرایشی رنگی (میکاپ)"],
  },
  "online-leave-in-hair-care-formulation": {
    cours: ["conditionneurs-cationiques-apres-shampoings", "polymeres-siloxanes-conditionnement-peau", "evaluation-performance-soins-capillaires"],
    ateliers: ["فرمولاسیون نرم‌کننده و ماسک مو"],
  },
  "online-sensitive-skin-formulation": {
    cours: ["peaux-reactives-dermatite-apaisement", "dermatite-inflammation-microcirculation-cutanee", "lipides-biologiques-barriere-stratum-corneum"],
    ateliers: ["فرمولاسیون برای پوست حساس و محصولات کودکان"],
  },
  "online-exfoliating-peel-formulation": {
    cours: ["hydroxy-acides-aha-bha-pha", "peeling-chimique-exfoliation-regenerante", "depigmentation-eclaircissant-anti-taches"],
    ateliers: ["فرمولاسیون سرم و محصولات مراقبت صورت"],
  },
  "online-deodorant-antiperspirant-formulation": {
    cours: [],
    ateliers: ["فرمولاسیون محصولات بهداشتی بدن", "نگهداری و پایداری محصولات آرایشی و بهداشتی"],
  },
  "online-eye-contour-formulation": {
    cours: ["dermatite-inflammation-microcirculation-cutanee", "humectants-hydratation-cutanee", "retinoides-bakuchiol-anti-age"],
    ateliers: ["فرمولاسیون سرم و محصولات مراقبت صورت"],
  },
  "online-innovative-actives-and-delivery-systems": {
    cours: ["proteines-peptides-soin-cutane-capillaire", "retinoides-bakuchiol-anti-age", "lipides-biologiques-barriere-stratum-corneum"],
    ateliers: ["توسعه و بهینه‌سازی فرمولاسیون"],
  },
  "online-preservative-system-selection": {
    cours: ["evaluation-performance-soins-peau-humaine"],
    ateliers: ["نگهداری و پایداری محصولات آرایشی و بهداشتی", "کنترل کیفیت و ارزیابی محصولات آرایشی و بهداشتی"],
  },
  "online-stability-and-formulation-optimization": {
    cours: ["emulsions-fondamentales-hipe-texture", "epaississants-gommes-rheologie", "evaluation-performance-soins-peau-humaine"],
    ateliers: ["نگهداری و پایداری محصولات آرایشی و بهداشتی", "توسعه و بهینه‌سازی فرمولاسیون"],
  },
  "online-quality-control-and-performance-testing": {
    cours: ["evaluation-performance-soins-peau-humaine", "evaluation-performance-soins-capillaires"],
    ateliers: ["کنترل کیفیت و ارزیابی محصولات آرایشی و بهداشتی"],
  },
};

/* Mapping inverse : slug de cours vidéo → formations EN LIGNE qui le référencent
   (les dossiers en ligne déjà publiés citent ces cours vidéo comme compléments). */
const EN_LIGNE_LIEES = {};
for (const [slugEnLigne, c] of Object.entries(COMPLEMENTS)) {
  for (const cv of c.cours || []) {
    (EN_LIGNE_LIEES[cv] ||= []).push(slugEnLigne);
  }
}


/* ------------------------------- ابزارها ------------------------------- */

const fa = (n) => new Intl.NumberFormat("fa-IR").format(n);
const echapper = (v) => String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

/* کاهش حجم تصویرها پیش از جاسازی (وگرنه PDF چند مگابایتی می‌شود).
   sharp یکی از وابستگی‌های انتقالی next است؛ اگر نبود، از فایل اصلی استفاده
   می‌کنیم (بدون افزودن وابستگی جدید به پروژه). فقط تصاویر شطرنجی کوچک
   می‌شوند — SVG برداری دست‌نخورده می‌ماند. */
let sharp = null;
try { sharp = require("sharp"); } catch { sharp = null; }

async function imgDataUri(relOuAbs, largeurCible) {
  if (!relOuAbs) return null;
  // دو نوع ورودی: مسیر مطلق فایل‌سیستم (مثل جلد کتاب‌ها از content/livres)
  // یا مسیر وب نسبت به public/ (مثل /images/…). ابتدا فایل، سپس public.
  const p = fs.existsSync(relOuAbs) ? relOuAbs : path.join(ROOT, "public", relOuAbs);
  if (!fs.existsSync(p)) return null;
  const ext = path.extname(p).toLowerCase();
  if (ext === ".svg") {
    return `data:image/svg+xml;base64,${fs.readFileSync(p).toString("base64")}`;
  }
  if (sharp && largeurCible) {
    try {
      const buf = await sharp(p).resize({ width: largeurCible }).jpeg({ quality: 82 }).toBuffer();
      return `data:image/jpeg;base64,${buf.toString("base64")}`;
    } catch { /* افت → فایل اصلی */ }
  }
  const mime = { ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp" }[ext];
  return mime ? `data:${mime};base64,${fs.readFileSync(p).toString("base64")}` : null;
}

/* جلد واقعی کتاب — همان منطق فقط-خواندنیِ app/api/covers/[slug]/route.ts :
   content/livres/<slug>/images/couverture/couverture-<slug>.{jpg,png,webp} یا couverture.* */
function couvertureLivre(slug) {
  const base = path.join(ROOT, "content", "livres", slug, "images", "couverture");
  if (!fs.existsSync(base)) return null;
  const noms = [`couverture-${slug}.jpg`, `couverture-${slug}.png`, `couverture-${slug}.webp`, "couverture.jpg", "couverture.png", "couverture.webp"];
  for (const n of noms) {
    if (fs.existsSync(path.join(base, n))) return path.join(base, n);
  }
  const autre = fs.readdirSync(base).find((f) => /\.(jpg|jpeg|png|webp)$/i.test(f));
  return autre ? path.join(base, autre) : null;
}

/* تصویر دورهٔ ویدیویی — lib/cours-images.ts بر اساس urlSlug (وب‌پی، جایگزین jpg). */
async function imageCoursVideo(cours) {
  const v = visuelCours(cours.urlSlug || cours.slug);
  if (!v) return null;
  const webp = await imgDataUri(v.src, 400);
  return webp || (await imgDataUri(v.src.replace(/\.webp$/, ".jpg"), 400));
}

async function lireLivre(slug) {
  const l = LIVRES.find((x) => x.slug === slug);
  if (!l) return null;
  return {
    titre: l.titre,
    url: `${SITE_URL}/books/${l.urlSlug || l.slug}`,
    couverture: await imgDataUri(couvertureLivre(slug), 240),
    couleur: l.couleur,
    pages: l.pages,
  };
}
async function lireArticle(slug) {
  const a = ARTICLES.find((x) => x.slug === slug && x.publie !== false);
  if (!a) return null;
  return { titre: a.titre, url: `${SITE_URL}/blog/${a.slug}`, image: await imgDataUri(a.image, 400), tempsLecture: a.tempsLecture };
}
async function lireCours(slug) {
  const c = COURS.find((x) => x.slug === slug);
  if (!c) return null;
  return {
    titre: c.titre,
    url: `${SITE_URL}/video-cosmetic-formulation-courses/${c.urlSlug || c.slug}`,
    image: await imageCoursVideo(c),
    dureeHeures: c.dureeHeures,
    seances: c.seances,
  };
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

/* ---------------------- دارایی‌های تصویری مشترک ---------------------- */

const PHOTO_FORMATEUR = await imgDataUri("/images/formations-en-ligne/dr-aria-moradkhani.jpg", 480);
const VISUEL_FORMATION_EN_LIGNE = await imgDataUri("/images/formations-en-ligne/programme-formulation-en-ligne.svg");

/* پالت جلد طرح‌دار کتاب‌های بدون فایل جلد — همان TEINTES کامپوننت BookCover. */
const TEINTES = {
  pin: { moyen: "#2a6b57", fonce: "#123328" },
  laiton: { moyen: "#b98026", fonce: "#74500f" },
  argile: { moyen: "#b5644a", fonce: "#77381f" },
  prune: { moyen: "#5b3b57", fonce: "#372234" },
  sauge: { moyen: "#7d9b83", fonce: "#4d6a55" },
  encre: { moyen: "#24312c", fonce: "#131d19" },
};

const CSS_DOCUMENT = `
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
.couverture__marque--logo { flex-direction: column; align-items: flex-start; gap: 6px; }
.couverture__logo { height: 46px; width: auto; display: block; }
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

.etape { display: flex; gap: 12px; margin-bottom: 10px; break-inside: avoid; }
.etape__n { flex: none; width: 30px; height: 30px; border-radius: 50%; background: #e9f0ec; color: #17453a; border: 1px solid #93ae9f; display: grid; place-items: center; font-weight: 800; font-size: 0.85rem; margin-top: 4px; }
.etape div h3 { font-size: 0.98rem; color: #0b1f1a; }
.etape div p { margin: 2px 0 0; font-size: 0.9rem; color: #56655d; }

.probleme { border-inline-start: 4px solid #a03024; }
.solution { border-inline-start: 4px solid #2a6b57; }

/* ---------- مدرس ---------- */
.formateur { display: flex; gap: 20px; align-items: flex-start; background: #fff; border: 1px solid #e4dece; border-radius: 14px; padding: 18px; break-inside: avoid; }
.formateur__photo { flex: none; width: 108px; height: 135px; object-fit: cover; border-radius: 10px; border: 1px solid #e4dece; box-shadow: 0 2px 8px rgba(7,21,18,.08); }
.formateur__corps { min-width: 0; }
.formateur__corps h3 { font-size: 1.12rem; color: #0b1f1a; margin-bottom: 2px; }
.formateur__role { color: #b97f1a !important; font-weight: 700; font-size: 0.85rem !important; margin-bottom: 8px !important; }
.formateur__corps p { font-size: 0.9rem; }

/* ---------- کارت‌های منابع مکمل ---------- */
.groupe-titre { margin: 14px 0 6px; font-size: 1rem; color: #17453a; }
.cartes { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.carte-r { display: flex; gap: 12px; align-items: flex-start; border: 1px solid #e4dece; border-radius: 12px; padding: 10px 12px; background: #fff; text-decoration: none; color: inherit; border-bottom: 1px solid #e4dece; break-inside: avoid; }
.carte-r:hover { border-color: #d99a2b; }
.carte-r > img, .carte-r .couverture-fantome { flex: none; border-radius: 8px; border: 1px solid #eee8d8; object-fit: cover; }
.carte-r--livre > img, .carte-r--livre .couverture-fantome { width: 54px; height: 76px; }
.carte-r--visuel > img { width: 86px; height: 57px; }
.tuile-icone { flex: none; width: 46px; height: 46px; border-radius: 10px; background: linear-gradient(160deg, #17453a, #0b1f1a); color: #e3b164; display: grid; place-items: center; font-size: 1.05rem; font-weight: 800; }
.tuile-icone--texte { font-size: 0.6rem; line-height: 1.5; }
.couverture-fantome { display: flex; flex-direction: column; align-items: center; justify-content: space-between; padding: 7px 5px; text-align: center; overflow: hidden; }
.couverture-fantome__filet { width: 100%; height: 3px; background: #e3b164; border-radius: 2px; }
.couverture-fantome__titre { color: #f2efe4; font-size: 7px; font-weight: 700; line-height: 1.6; overflow: hidden; max-height: 44px; }
.couverture-fantome__marque { color: #ecd19b; font-size: 5.5px; letter-spacing: 0.5px; }
.carte-r__txt { display: flex; flex-direction: column; gap: 1px; min-width: 0; }
.carte-r__type { font-size: 0.66rem; font-weight: 800; color: #b97f1a; letter-spacing: 0.2px; }
.carte-r__titre { font-size: 0.84rem; font-weight: 700; color: #0b1f1a; line-height: 1.75; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.carte-r__meta { font-size: 0.72rem; color: #56655d; }
.carte-r__lien { font-size: 0.72rem; font-weight: 700; color: #1d5648; margin-top: auto; }

.contact-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 18px; margin-top: 6px; }
.contact-grid p { margin: 0; font-size: 0.92rem; }

.pied-page { margin-top: 30px; border-top: 2px solid #e4dece; padding-top: 12px; color: #7c8a82; font-size: 0.78rem; display: flex; justify-content: space-between; }
`;

const CSS_VIDEO = `
/* ---------- spécifique dossiers vidéo ---------- */
.couverture__visuel { margin-top: 22px; border-radius: 12px; overflow: hidden; border: 1px solid rgba(242,239,228,.22); box-shadow: 0 14px 30px rgba(0,0,0,.35); }
.couverture__visuel img { display: block; width: 100%; max-height: 118mm; object-fit: cover; }
.faq-item { background: #fff; border: 1px solid #e4dece; border-radius: 12px; padding: 10px 16px; margin-bottom: 8px; break-inside: avoid; }
.faq-item h3 { font-size: 0.93rem; color: #17453a; margin-bottom: 2px; }
.faq-item p { margin: 0; font-size: 0.88rem; color: #56655d; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px; }
.chips span { background: #e9f0ec; border: 1px solid #93ae9f; color: #17453a; border-radius: 999px; padding: 4px 14px; font-size: 0.82rem; font-weight: 700; }
.module { margin-bottom: 12px; break-inside: avoid; }
.module h3 { font-size: 0.98rem; color: #0b1f1a; margin-bottom: 2px; }
`;

/* ------------------------------ قالب HTML ------------------------------ */

/** کارت منبع مکمل — تصویر (یا جلد طرح‌دار کتاب) + نشان نوع + عنوان + متا. */
function carteRessource(r) {
  // r = { url, type, titre, meta?, image? (dataURI), variante: "livre"|"visuel"|"texte", couleurLivre? }
  let visuel = "";
  if (r.variante === "livre") {
    visuel = r.image
      ? `<img src="${r.image}" alt="${echapper(r.titre)}" />`
      : `<div class="couverture-fantome" style="background:linear-gradient(160deg,${TEINTES[r.couleurLivre]?.moyen || TEINTES.laiton.moyen},${TEINTES[r.couleurLivre]?.fonce || TEINTES.laiton.fonce})"><span class="couverture-fantome__filet"></span><span class="couverture-fantome__titre">${echapper(r.titre)}</span><span class="couverture-fantome__marque">زیبولوژی</span></div>`;
  } else if (r.variante === "visuel") {
    visuel = r.image
      ? `<img src="${r.image}" alt="${echapper(r.titre)}" />`
      : `<div class="tuile-icone">✦</div>`;
  } else {
    visuel = `<div class="tuile-icone tuile-icone--texte">${echapper(r.icone || "✦")}</div>`;
  }
  return `<a class="carte-r carte-r--${r.variante}" href="${echapper(r.url)}">
    ${visuel}
    <span class="carte-r__txt">
      <span class="carte-r__type">${echapper(r.type)}</span>
      <span class="carte-r__titre">${echapper(r.titre)}</span>
      ${r.meta ? `<span class="carte-r__meta">${echapper(r.meta)}</span>` : ""}
      <span class="carte-r__lien">مشاهده ↗</span>
    </span>
  </a>`;
}

async function htmlFormation(f) {
  const complements = COMPLEMENTS[f.slug] || {};
  const [livres, articles, cours, ateliers] = await Promise.all([
    Promise.all((f.livres || []).map(lireLivre)).then((l) => l.filter(Boolean)),
    Promise.all((f.articles || []).map(lireArticle)).then((l) => l.filter(Boolean)),
    Promise.all((complements.cours || []).map(lireCours)).then((l) => l.filter(Boolean)),
    Promise.all((complements.ateliers || []).map(lireAtelier)).then((l) => l.filter(Boolean)),
  ]);
  const similaires = formationsSimilaires(f.slug, 2).map((s) => ({
    titre: s.titre,
    url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${s.slug}`,
    niveau: s.niveau,
    dureeHeures: s.dureeHeures,
  }));
  const urlFormation = `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${f.slug}`;

  const section = (num, titre, contenu) => `
    <section class="bloc">
      <h2><span class="bloc__num">${fa(num)}</span>${echapper(titre)}</h2>
      ${contenu}
    </section>`;

  const para = (t) => `<p>${echapper(t)}</p>`;
  const puces = (items) => `<ul class="puces">${items.map((i) => `<li>${echapper(i)}</li>`).join("")}</ul>`;
  const groupeCartes = (titre, cartes) =>
    cartes.length ? `<h3 class="groupe-titre">${echapper(titre)}</h3><div class="cartes">${cartes.join("")}</div>` : "";

  return `<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>${echapper(f.titre)}</title>
<style>${CSS_DOCUMENT}${CSS_VIDEO}</style></head>
<body>

<!-- جلد -->
<div class="couverture">
  <div class="couverture__marque couverture__marque--logo">
    <img class="couverture__logo" src="${LOGO_IMG}" alt="زیبولوژی" />
    <div class="couverture__tag">آموزش فرمولاسیون آرایشی و بهداشتی</div>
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
  <div class="formateur">
    ${PHOTO_FORMATEUR ? `<img class="formateur__photo" src="${PHOTO_FORMATEUR}" alt="دکتر آریا مرادخانی — مدرس دوره" />` : ""}
    <div class="formateur__corps">
      <h3>دکتر آریا مرادخانی</h3>
      <p class="formateur__role">داروساز · متخصص فرمولاسیون آرایشی و بهداشتی · مدرس این دوره</p>
      <p>مسیر حرفه‌ای او از داروسازی آغاز شد و به فرمولاسیون محصولات آرایشی و بهداشتی رسید؛ همین پیشینه باعث می‌شود آموزش او بر پایهٔ داده، محاسبه و اندازه‌گیری بنا شود، نه بر توصیه‌های عمومی. تمرکز او طراحی، توسعه و بهینه‌سازی فرمولاسیون‌های پوست، مو و شوینده است — از امولسیون‌ها و سرم‌ها تا ضدآفتاب‌ها و سامانه‌های نگهدارنده.</p>
      <p>او طراحی و تدریس دوره‌های آنلاین فرمولاسیون و کنترل کیفیت را بر عهده دارد و در طول هر دوره به پرسش‌های فنی شرکت‌کنندگان پاسخ می‌دهد.</p>
    </div>
  </div>
  ${puces([
    "دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران",
    "تخصص در فرمولاسیون محصولات آرایشی و بهداشتی",
    "تجربه در توسعه و بهینه‌سازی فرمولاسیون پوست، مو و شوینده",
    "طراحی و تدریس دوره‌های آنلاین فرمولاسیون و کنترل کیفیت",
    "پاسخ به پرسش‌های فنی شرکت‌کنندگان در طول هر دوره",
  ])}
`)}

${section(10, "منابع و دوره‌های مکمل", `
  ${groupeCartes("کتاب‌های مرتبط", livres.map((l) => carteRessource({
    url: l.url, type: "کتاب PDF", titre: l.titre, variante: "livre",
    image: l.couverture, couleurLivre: l.couleur,
    meta: l.pages ? `${fa(l.pages)} صفحه` : undefined,
  })))}
  ${groupeCartes("مقالات پیشنهادی", articles.map((a) => carteRessource({
    url: a.url, type: "مقالهٔ آموزشی", titre: a.titre, variante: "visuel",
    image: a.image, meta: a.tempsLecture ? `${fa(a.tempsLecture)} دقیقه مطالعه` : undefined,
  })))}
  ${groupeCartes("دوره‌های ویدیویی مرتبط", cours.map((c) => carteRessource({
    url: c.url, type: "دورهٔ ویدیویی", titre: c.titre, variante: "visuel",
    image: c.image, meta: `${fa(c.dureeHeures)} ساعت · ${fa(c.seances)} جلسه`,
  })))}
  ${groupeCartes("کارگاه‌های حضوری مرتبط", ateliers.map((a) => carteRessource({
    url: a.url, type: "کارگاه حضوری", titre: a.titre, variante: "texte", icone: "حضوری",
  })))}
  ${groupeCartes("دوره‌های آنلاین مشابه", similaires.map((s) => carteRessource({
    url: s.url, type: "دورهٔ آنلاین", titre: s.titre, variante: "visuel",
    image: VISUEL_FORMATION_EN_LIGNE, meta: `${echapper(s.niveau)} · ${fa(s.dureeHeures)} ساعت`,
  })))}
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
  <span>زیبولوژی — آموزش فرمولاسیون آرایشی و بهداشتی</span>
  <a href="${echapper(SITE_URL)}">${echapper(SITE_URL)}</a>
</div>

</body></html>`;
}


/* ---------------------- دفترچهٔ دورهٔ ویدیویی ---------------------- */

/** Dossier PDF d'un cours VIDÉO — même gabarit graphique que les formations
 *  en ligne, contenu propre aux fiches vidéo : contenu éditorial détaillé
 *  (data/cours-contenu.json), programme modulaire, matières clés, FAQ,
 *  livres/articles liés (coursAssocies / coursLie), cours du même pôle et
 *  formations en ligne qui citent ce cours. */
async function htmlCoursVideo(c) {
  const contenu = CONTENUS_VIDEO[c.slug] || {};
  const urlCours = `${SITE_URL}/video-cosmetic-formulation-courses/${c.urlSlug || c.slug}`;
  const visuel = await imageCoursVideo(c);

  /* ressources liées réelles */
  const livres = (LIVRES.filter((l) => (l.coursAssocies || []).includes(c.slug) && l.publie !== false)).slice(0, 6);
  const livresRestants = Math.max(0, LIVRES.filter((l) => (l.coursAssocies || []).includes(c.slug) && l.publie !== false).length - 6);
  const tousArticles = ARTICLES.filter((a) => a.coursLie === c.slug && a.publie !== false);
  const articles = tousArticles.slice(0, 8);
  const articlesRestants = Math.max(0, tousArticles.length - 8);
  const memePole = COURS.filter((x) => x.pole === c.pole && x.slug !== c.slug).slice(0, 4);
  const memePoleRestant = Math.max(0, COURS.filter((x) => x.pole === c.pole && x.slug !== c.slug).length - 4);
  const enLigne = (EN_LIGNE_LIEES[c.slug] || [])
    .map((slug) => FORMATIONS_EN_LIGNE.find((f) => f.slug === slug))
    .filter(Boolean)
    .slice(0, 2);

  const section = (num, titre, contenuHtml) => `
    <section class="bloc">
      <h2><span class="bloc__num">${fa(num)}</span>${echapper(titre)}</h2>
      ${contenuHtml}
    </section>`;
  const para = (t) => `<p>${echapper(t)}</p>`;
  const puces = (items) => `<ul class="puces">${items.map((i) => `<li>${echapper(i)}</li>`).join("")}</ul>`;
  const groupeCartes = (titre, cartes, reste, noteReste) =>
    cartes.length ? `<h3 class="groupe-titre">${echapper(titre)}</h3><div class="cartes">${cartes.join("")}</div>${reste > 0 ? `<p style="font-size:0.78rem;color:#56655d;margin:4px 2px 0;">…${echapper(noteReste)}</p>` : ""}` : "";

  /* programme : titres réécrits (contenu.titres) ou programme officiel,
     un paragraphe éditorial par module (contenu.modules). */
  const nbModules = Math.max(c.programme?.length || 0, contenu.modules?.length || 0);
  const modulesHtml = [];
  for (let i = 0; i < nbModules; i++) {
    const titre = contenu.titres?.[i] || c.programme?.[i] || `ماژول ${fa(i + 1)}`;
    const texte = contenu.modules?.[i];
    modulesHtml.push(`<div class="module"><h3>${echapper(titre)}</h3>${texte ? para(texte) : ""}</div>`);
  }

  return `<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>${echapper(c.titre)}</title>
<style>${CSS_DOCUMENT}${CSS_VIDEO}</style></head>
<body>

<!-- جلد -->
<div class="couverture">
  <div class="couverture__marque couverture__marque--logo">
    <img class="couverture__logo" src="${LOGO_IMG}" alt="زیبولوژی" />
    <div class="couverture__tag">آموزش فرمولاسیون آرایشی و بهداشتی</div>
  </div>
  <span class="couverture__badge">${echapper(c.pole.replace(/^قطب [۰-۹0-9]+ — /, ""))} · دورهٔ ویدیویی</span>
  <h1>${echapper(c.titre)}</h1>
  <p class="couverture__sous">${echapper(c.sousTitre)}</p>
  <div class="couverture__meta">
    <span>سطح: ${echapper(c.niveau)}</span>
    <span>${fa(c.seances)} بخش ویدیویی</span>
    <span>${fa(c.dureeHeures)} ساعت آموزش</span>
    <span>دسترسی دائمی</span>
  </div>
  ${visuel ? `<div class="couverture__visuel"><img src="${visuel}" alt="${echapper(c.titre)}" /></div>` : ""}
  <div class="couverture__pied">
    <span>دفترچهٔ آموزشی دوره — برنامهٔ کامل</span>
    <a href="${echapper(urlCours)}">${echapper(SITE_URL.replace(/^https?:\/\//, ""))}</a>
  </div>
</div>

${section(1, "معرفی دوره", `
  ${para(contenu.pourquoi || c.description)}
  ${contenu.pourQui ? para(contenu.pourQui) : ""}
  <div class="encadre"><strong>خلاصه:</strong> ${echapper(c.resume)}</div>
`)}

${section(2, "اهداف آموزشی و نتیجهٔ پایانی", `
  <h3 style="margin-bottom:6px;font-size:1rem;color:#17453a;">در این دوره می‌آموزید:</h3>
  ${puces(contenu.points || [])}
  ${contenu.resultat ? `<div class="encadre"><strong>نتیجهٔ پایانی:</strong> ${echapper(contenu.resultat)}</div>` : ""}
`)}

${section(3, "برنامهٔ کامل دوره", `
  ${modulesHtml.join("")}
  ${contenu.complement ? `<div class="encadre">${echapper(contenu.complement)}</div>` : ""}
`)}

${section(4, "کار عملی، تجهیزات و مواد اولیه", `
  ${contenu.pratique ? para(contenu.pratique) : ""}
  <h3 style="margin:10px 0 4px;font-size:1rem;color:#17453a;">تجهیزات مورد نیاز</h3>
  ${para(equipementDuCours(c, contenu))}
  ${c.matieres?.length ? `<h3 style="margin:10px 0 0;font-size:1rem;color:#17453a;">مواد اولیهٔ کلیدی بررسی‌شده</h3><div class="chips">${c.matieres.map((m) => `<span>${echapper(m)}</span>`).join("")}</div>` : ""}
`)}

${section(5, "عیب‌یابی و پرسش‌های متداول", `
  ${contenu.erreurs ? para(contenu.erreurs) : ""}
  ${(contenu.faq || []).map((f) => `<div class="faq-item"><h3>؟ ${echapper(f.q)}</h3><p>${echapper(f.a)}</p></div>`).join("")}
`)}

${section(6, "اطلاعات عملی دوره", `
  <table>
    <tbody>
      <tr><td style="width:32%"><strong>قطب آموزشی</strong></td><td>${echapper(c.pole)}</td></tr>
      <tr><td><strong>سطح</strong></td><td>${echapper(c.niveau)}</td></tr>
      <tr><td><strong>حجم دوره</strong></td><td>${fa(c.seances)} بخش ویدیویی — ${fa(c.dureeHeures)} ساعت آموزش</td></tr>
      <tr><td><strong>دسترسی</strong></td><td>دائمی، با به‌روزرسانی‌های همان دوره</td></tr>
      <tr><td><strong>شهریه</strong></td><td>${fa(c.prix)} تومان</td></tr>
      <tr><td><strong>صفحهٔ ثبت‌نام</strong></td><td><a href="${echapper(urlCours)}">${echapper(urlCours)}</a></td></tr>
    </tbody>
  </table>
`)}

${section(7, "مدرس دوره", `
  <div class="formateur">
    ${PHOTO_FORMATEUR ? `<img class="formateur__photo" src="${PHOTO_FORMATEUR}" alt="دکتر آریا مرادخانی — مدرس دوره" />` : ""}
    <div class="formateur__corps">
      <h3>دکتر آریا مرادخانی</h3>
      <p class="formateur__role">داروساز · متخصص فرمولاسیون آرایشی و بهداشتی · مدرس این دوره</p>
      <p>مسیر حرفه‌ای او از داروسازی آغاز شد و به فرمولاسیون محصولات آرایشی و بهداشتی رسید؛ همین پیشینه باعث می‌شود آموزش او بر پایهٔ داده، محاسبه و اندازه‌گیری بنا شود، نه بر توصیه‌های عمومی. تمرکز او طراحی، توسعه و بهینه‌سازی فرمولاسیون‌های پوست، مو و شوینده است — از امولسیون‌ها و سرم‌ها تا ضدآفتاب‌ها و سامانه‌های نگهدارنده.</p>
      <p>او طراحی و تدریس دوره‌های ویدیویی و آنلاین فرمولاسیون و کنترل کیفیت را بر عهده دارد و به پرسش‌های فنی شرکت‌کنندگان پاسخ می‌دهد.</p>
    </div>
  </div>
  ${puces([
    "دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران",
    "تخصص در فرمولاسیون محصولات آرایشی و بهداشتی",
    "تجربه در توسعه و بهینه‌سازی فرمولاسیون پوست، مو و شوینده",
    "طراحی و تدریس دوره‌های آنلاین فرمولاسیون و کنترل کیفیت",
    "پاسخ به پرسش‌های فنی شرکت‌کنندگان در طول هر دوره",
  ])}
`)}

${section(8, "منابع و مطالعات تکمیلی", `
  ${groupeCartes("کتاب‌های مرتبط با این دوره", await Promise.all(livres.map(async (l) => carteRessource({
    url: `${SITE_URL}/books/${l.urlSlug || l.slug}`, type: "کتاب PDF", titre: l.titre, variante: "livre",
    image: await imgDataUri(couvertureLivre(l.slug), 240), couleurLivre: l.couleur,
    meta: l.pages ? `${fa(l.pages)} صفحه` : undefined,
  }))), livresRestants, `و ${fa(livresRestants)} کتاب دیگر مرتبط در صفحهٔ کتاب‌های سایت`)}
  ${groupeCartes("مقالات مرتبط با این دوره", await Promise.all(articles.map(async (a) => carteRessource({
    url: `${SITE_URL}/blog/${a.slug}`, type: "مقالهٔ آموزشی", titre: a.titre, variante: "visuel",
    image: await imgDataUri(a.image, 400), meta: a.tempsLecture ? `${fa(a.tempsLecture)} دقیقه مطالعه` : undefined,
  }))), articlesRestants, `و ${fa(articlesRestants)} مقالهٔ دیگر در وبلاگ`)}
  ${groupeCartes("دوره‌های ویدیویی دیگر در همین قطب", await Promise.all(memePole.map(async (x) => carteRessource({
    url: `${SITE_URL}/video-cosmetic-formulation-courses/${x.urlSlug || x.slug}`, type: "دورهٔ ویدیویی", titre: x.titre, variante: "visuel",
    image: await imageCoursVideo(x), meta: `${fa(x.dureeHeures)} ساعت · ${fa(x.seances)} بخش`,
  }))), memePoleRestant, `و ${fa(memePoleRestant)} دورهٔ دیگر در همین قطب`)}
  ${groupeCartes("دوره‌های آنلاین زندهٔ مرتبط", await Promise.all(enLigne.map(async (f) => carteRessource({
    url: `${SITE_URL}${BASE_FORMATIONS_EN_LIGNE}/${f.slug}`, type: "دورهٔ آنلاین", titre: f.titre, variante: "visuel",
    image: VISUEL_FORMATION_EN_LIGNE, meta: `${echapper(f.niveau)} · ${fa(f.dureeHeures)} ساعت`,
  }))), 0, "")}
  ${carteRessource({ url: `${SITE_URL}/in-person-cosmetic-formulation-workshops`, type: "کارگاه حضوری", titre: "کارگاه‌های حضوری فرمولاسیون — ساخت محصول در آزمایشگاه، کنار مدرس", variante: "texte", icone: "حضوری" })}
`)}

${section(9, "تماس و مشاوره", `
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
  <span>زیبولوژی — آموزش فرمولاسیون آرایشی و بهداشتی</span>
  <a href="${echapper(SITE_URL)}">${echapper(SITE_URL)}</a>
</div>

</body></html>`;
}

/* ------------------------- ثبت مدخل منبع رایگان ------------------------- */

function enregistrerRessource(slug, titre, description, fichierRelatif) {
  let liste = [];
  try {
    liste = JSON.parse(fs.readFileSync(RESSOURCES_JSON, "utf8"));
    if (!Array.isArray(liste)) liste = [];
  } catch { liste = []; }
  const entree = {
    slug,
    titre,
    description,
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
  const html = await htmlFormation(f);
  // GARDER_HTML=1 → نگهداری HTML کنار PDF (بررسی بصری/اشکال‌زدایی)
  if (process.env.GARDER_HTML) {
    fs.mkdirSync(SORTIE_DIR, { recursive: true });
    fs.writeFileSync(path.join(SORTIE_DIR, `dossier-${f.slug}.html`), html, "utf8");
  }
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
    enregistrerRessource(`dossier-${f.slug}`, `دفترچهٔ آموزشی دوره: ${f.titre}`, f.resume, fichier);
    return { slug: f.slug, ok: true, pages: nbPages, octets };
  } finally {
    await page.close();
  }
}

/* -------------------- تولید PDF دورهٔ ویدیویی -------------------- */

async function genererVideo(browser, c) {
  const html = await htmlCoursVideo(c);
  if (process.env.GARDER_HTML) {
    fs.mkdirSync(SORTIE_DIR, { recursive: true });
    fs.writeFileSync(path.join(SORTIE_DIR, `dossier-video-${c.slug}.html`), html, "utf8");
  }
  const page = await browser.newPage();
  try {
    await page.setContent(html, { waitUntil: "load" });
    const fichier = `dossier-video-${c.slug}.pdf`;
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
    enregistrerRessource(`dossier-video-${c.slug}`, `دفترچهٔ آموزشی دورهٔ ویدیویی: ${c.titre}`, c.resume, fichier);
    return { slug: c.slug, ok: true, pages: nbPages, octets };
  } finally {
    await page.close();
  }
}

/* --------------------------------- اجرا --------------------------------- */

const args = process.argv.slice(2);
const tous = args.includes("--tous");
const videoTous = args.includes("--video-tous");
const modeVideo = videoTous || args.includes("--video");
const slugsDemandes = args.filter((a) => !a.startsWith("--"));
const cibles = modeVideo
  ? videoTous
    ? COURS
    : COURS.filter((c) => slugsDemandes.includes(c.slug))
  : tous
    ? FORMATIONS_EN_LIGNE
    : FORMATIONS_EN_LIGNE.filter((f) => slugsDemandes.includes(f.slug));

if (cibles.length === 0) {
  console.error("استفاده:");
  console.error("  node scripts/generer-pdf-formations.mjs <slug-دورهٔ آنلاین…> | --tous");
  console.error("  node scripts/generer-pdf-formations.mjs --video <slug-دورهٔ ویدیویی…> | --video-tous");
  if (modeVideo) console.error("دوره‌های ویدیویی:\n" + COURS.map((c) => `  ${c.slug}`).join("\n"));
  else console.error("دوره‌های آنلاین:\n" + FORMATIONS_EN_LIGNE.map((f) => `  ${f.slug}`).join("\n"));
  process.exit(1);
}

/* هشدار دربارهٔ کامپلمان‌های تعریف‌شده که در داده پیدا نمی‌شوند (غلط تایپی و…). */
for (const [slug, c] of Object.entries(COMPLEMENTS)) {
  for (const cs of c.cours) if (!COURS.some((x) => x.slug === cs)) console.warn(`⚠ دورهٔ ویدیویی «${cs}» (${slug}) یافت نشد`);
  for (const at of c.ateliers) if (!ATELIERS.some((a) => a.titre === at)) console.warn(`⚠ کارگاه «${at}» (${slug}) یافت نشد`);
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
    process.stdout.write(`• ${modeVideo ? "ویدیویی" : "آنلاین"} ${c.slug} … `);
    try {
      const r = modeVideo ? await genererVideo(browser, c) : await generer(browser, c);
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
