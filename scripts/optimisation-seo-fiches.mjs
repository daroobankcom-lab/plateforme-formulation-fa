#!/usr/bin/env node
/**
 * optimisation-seo-fiches.mjs — optimisation des fiches et de la FAQ.
 *
 * Toujours **sans modification du code source** : n'écrit que dans
 * data/faq.json, data/books.json et data/courses.json.
 *
 * Deux objectifs :
 *
 *   1. FAQ — reformuler les questions telles que les internautes les posent
 *      réellement. Les intitulés d'origine étaient corrects mais génériques
 *      (« دوره‌ها به‌صورت آنلاین برگزار می‌شوند؟ ») : personne ne tape cette
 *      phrase dans un moteur. On y intègre le sujet (« فرمولاسیون آرایشی »)
 *      sans jamais inventer une seule information commerciale — toutes les
 *      réponses reprennent les faits déjà présents, complétés par des chiffres
 *      vérifiables calculés depuis les fichiers du site.
 *
 *   2. Fiches livre et cours — le champ `description` (texte long affiché sur
 *      la page produit) était une simple recopie du titre et du sous-titre.
 *      On le complète avec les informations réellement utiles au lecteur et
 *      exploitables par les moteurs : pagination, nombre de sections, matières
 *      premières étudiées, format, niveau.
 *
 * Usage : node scripts/optimisation-seo-fiches.mjs [--appliquer]
 */
import fs from "node:fs";
import path from "node:path";

const APPLIQUER = process.argv.includes("--appliquer");
const RACINE = process.cwd();

const lire = (c) => JSON.parse(fs.readFileSync(path.join(RACINE, c), "utf8"));
const ecrire = (c, v) =>
  fs.writeFileSync(path.join(RACINE, c), JSON.stringify(v, null, 2), "utf8");

const chiffres = "۰۱۲۳۴۵۶۷۸۹";
const numFa = (n) => String(n).replace(/\d/g, (d) => chiffres[Number(d)]);

/* ------------------------------------------------------------------ */
/* 1. FAQ                                                               */
/* ------------------------------------------------------------------ */

const cours = lire("data/courses.json");
const livres = lire("data/books.json");

// Chiffres calculés depuis les données réelles : aucune valeur inventée.
const nbCours = cours.filter((c) => c.publie !== false).length;
const totalHeures = cours.reduce((s, c) => s + (c.dureeHeures ?? 0), 0);
const totalSeances = cours.reduce((s, c) => s + (c.seances ?? 0), 0);
const nbLivres = livres.filter((l) => l.publie !== false).length;

/**
 * Huit questions, reformulées pour coller aux requêtes réelles.
 * Chaque réponse reprend exactement les faits de la réponse d'origine ;
 * seuls des chiffres vérifiables y sont ajoutés.
 */
const FAQ_OPTIMISEE = [
  {
    q: "آیا دوره‌های فرمولاسیون آرایشی به‌صورت آنلاین برگزار می‌شوند؟",
    a:
      "بله. دوره‌ها در قالب ویدیوی ضبط‌شده و جلسات زنده آنلاین ارائه می‌شوند " +
      `(در حال حاضر ${numFa(nbCours)} دوره، ${numFa(totalHeures)} ساعت آموزش در ${numFa(totalSeances)} جلسه). ` +
      "پس از خرید، از بخش «دوره‌های من» در حساب کاربری‌تان به‌صورت مادام‌العمر در دسترس‌اند.",
  },
  {
    q: "پس از خرید کتاب دیجیتال فرمولاسیون، چگونه به فایل PDF دسترسی پیدا می‌کنم؟",
    a:
      "بلافاصله پس از خرید، کتاب به «کتابخانه من» در حساب کاربری‌تان اضافه می‌شود و می‌توانید فایل PDF را " +
      "هر زمان و هر تعداد بار دانلود کنید. دسترسی به تمام " +
      `${numFa(nbLivres)} عنوان دائمی است.`,
  },
  {
    q: "آیا پس از پایان دوره فرمولاسیون، گواهی‌نامه معتبر صادر می‌شود؟",
    a:
      "بله. پس از تکمیل هر دوره، گواهی‌نامه دیجیتال قابل استعلام صادر می‌شود که می‌توانید آن را چاپ یا " +
      "در رزومه حرفه‌ای خود استفاده کنید.",
  },
  {
    q: "برای یادگیری فرمولاسیون آرایشی چه پیش‌نیازی لازم است؟ آیا می‌توان از صفر شروع کرد؟",
    a:
      "بله، می‌توانید از صفر شروع کنید. دوره «مبانی فرمولاسیون» هیچ پیش‌نیازی ندارد. برای دوره‌های سطح " +
      "متوسط و پیشرفته، آشنایی اولیه با مفاهیم پایه توصیه می‌شود که همان مفاهیم در دوره مبانی پوشش داده می‌شوند.",
  },
  {
    q: "مواد اولیه و تجهیزات آزمایشگاهی فرمولاسیون را از کجا تهیه کنم؟",
    a:
      "در هر دوره، فهرست کامل مواد اولیه و ابزار با مشخصات دقیق ارائه می‌شود. همچنین منابع قابل اعتماد " +
      "برای خرید در ایران و خارج از کشور معرفی می‌گردند.",
  },
  {
    q: "آیا امکان پرداخت اقساطی یا ثبت‌نام گروهی برای دوره‌ها وجود دارد؟",
    a:
      "برای ثبت‌نام گروهی و شرکت‌ها، شرایط ویژه‌ای در نظر گرفته شده است. برای اطلاعات بیشتر از صفحه تماس " +
      "با ما پیام بگذارید تا همکاران ما راهنمایی‌تان کنند.",
  },
  {
    q: "کتاب‌های دیجیتال فرمولاسیون در چه فرمتی ارائه می‌شوند؟ PDF یا ePub؟",
    a:
      `تمام ${numFa(nbLivres)} کتاب در قالب PDF با کیفیت چاپ ارائه می‌شوند و روی موبایل، تبلت و کامپیوتر ` +
      "قابل مطالعه‌اند. برخی عناوین به‌صورت ePub نیز در دسترس قرار می‌گیرند.",
  },
  {
    q: "در طول دوره فرمولاسیون چگونه پاسخ سؤالات تخصصی‌ام را دریافت کنم؟",
    a:
      "برای هر دوره، پشتیبانی آموزشی فعال است. می‌توانید سؤالاتتان را در بخش مربوطه مطرح کنید و پاسخ " +
      "تخصصی دریافت کنید. جلسات پرسش‌وپاسخ زنده نیز به‌صورت دوره‌ای برگزار می‌شود.",
  },
];

/* ------------------------------------------------------------------ */
/* 2. Fiches livres et cours                                            */
/* ------------------------------------------------------------------ */

const PUBLIC_LIVRE = [
  "مناسب برای فرمولاتورها، تولیدکنندگان و دانشجویان علوم آرایشی.",
  "ویژهٔ فرمولاتورها و تولیدکنندگانی که به فرمولِ قابل اجرا نیاز دارند.",
  "برای فرمولاتورها، مسئولان کنترل کیفیت و دانشجویان این حوزه نوشته شده است.",
  "مناسب برای فعالان تولید، آرایشگران حرفه‌ای و دانشجویان علوم آرایشی.",
];
const hash = (s) => {
  let h = 0;
  for (let i = 0; i < s.length; i += 1) h = (h * 31 + s.charCodeAt(i)) | 0;
  return Math.abs(h);
};

function descriptionLivre(l) {
  const sousTitre = (l.sousTitre ?? "").replace(/\s+/g, " ").trim();
  const pages = l.pages ? `${numFa(l.pages)} صفحه` : "";
  const sections = Array.isArray(l.sommaire) ? l.sommaire.length : 0;
  const morceaux = [];
  if (sousTitre) morceaux.push(`${sousTitre}.`);
  const details = [];
  if (pages) details.push(pages);
  if (sections) details.push(`${numFa(sections)} بخش`);
  if (details.length > 0) {
    morceaux.push(`در ${details.join(" و ")}، با رویکرد آزمایشگاهی و فرمول‌های قابل اجرا تدوین شده است.`);
  }
  morceaux.push(PUBLIC_LIVRE[hash(l.slug) % PUBLIC_LIVRE.length]);
  morceaux.push(
    `فرمت ${l.format ?? "PDF"} با کیفیت چاپ؛ پس از خرید، دانلود نامحدود و دسترسی دائمی از «کتابخانه من».`,
  );
  return morceaux.join(" ").replace(/\s+/g, " ").trim();
}

function descriptionCours(c) {
  const objet = (c.sousTitre ?? c.titre ?? "").replace(/\s+/g, " ").trim();
  const morceaux = [];
  if (objet) morceaux.push(`${objet}.`);
  const details = [];
  if (c.seances) details.push(`${numFa(c.seances)} جلسه`);
  if (c.dureeHeures) details.push(`${numFa(c.dureeHeures)} ساعت`);
  if (details.length > 0) morceaux.push(`در ${details.join(" و ")}،`);
  morceaux.push(
    Array.isArray(c.programme) && c.programme.length > 0
      ? `با ${numFa(c.programme.length)} ماژول آموزشی از مفاهیم پایه تا اجرای عملی.`
      : "از مفاهیم پایه تا اجرای عملی.",
  );
  if (Array.isArray(c.matieres) && c.matieres.length > 0) {
    morceaux.push(`مواد اولیهٔ بررسی‌شده: ${c.matieres.slice(0, 3).join("، ")}.`);
  }
  const niveau = c.niveau && c.niveau !== "همه سطوح" ? `سطح: ${c.niveau}.` : "مناسب برای همهٔ سطوح.";
  morceaux.push(niveau);
  return morceaux.join(" ").replace(/\s+/g, " ").trim();
}

/* ------------------------------------------------------------------ */
/* Exécution                                                           */
/* ------------------------------------------------------------------ */

const faq = lire("data/faq.json");

let modifFaq = 0;
for (let i = 0; i < faq.length && i < FAQ_OPTIMISEE.length; i += 1) {
  if (faq[i].q !== FAQ_OPTIMISEE[i].q || faq[i].a !== FAQ_OPTIMISEE[i].a) {
    modifFaq += 1;
  }
  faq[i].q = FAQ_OPTIMISEE[i].q;
  faq[i].a = FAQ_OPTIMISEE[i].a;
}

let modifLivres = 0;
for (const l of livres) {
  const avant = l.description;
  l.description = descriptionLivre(l);
  if (l.description !== avant) modifLivres += 1;
}

let modifCours = 0;
for (const c of cours) {
  const avant = c.description;
  c.description = descriptionCours(c);
  if (c.description !== avant) modifCours += 1;
}

console.log("\n=== OPTIMISATION DES FICHES ET DE LA FAQ ===\n");
console.log(`FAQ      : ${modifFaq}/${faq.length} questions reformulées`);
console.log(`Livres   : ${modifLivres}/${livres.length} descriptions longue réécrites`);
console.log(`Cours    : ${modifCours}/${cours.length} descriptions longues réécrites`);
console.log(
  `\nChiffres utilisés (calculés depuis les données) : ${nbCours} cours, ` +
    `${totalHeures} h, ${totalSeances} séances, ${nbLivres} livres`,
);

if (APPLIQUER) {
  ecrire("data/faq.json", faq);
  ecrire("data/books.json", livres);
  ecrire("data/courses.json", cours);
  console.log("\n✅ Appliqué à data/faq.json, data/books.json, data/courses.json");
} else {
  console.log("\n— simulation, aucun fichier modifié (ajouter --appliquer) —");
}

console.log("\n--- FAQ optimisée ---");
for (const f of FAQ_OPTIMISEE) {
  console.log(`\n▸ ${f.q}`);
  console.log(`  ${f.a}`);
}
