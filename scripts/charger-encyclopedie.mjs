#!/usr/bin/env node
// scripts/charger-encyclopedie.mjs — بارگذاری دانشنامۀ تخصصی در PostgreSQL.
//
// اجرای idempotent : دوبار اجرا هیچ ردیف تکراری نمی‌سازد؛ ردیف‌های حذف‌شدهٔ
// منبع (JSON) از جداول kgb_* پاک می‌شوند تا دیتابیس همیشه آینۀ دقیق منبع
// باشد (منبع حقیقت = data/encyclopedie/*.json در Git). آمار دانلود
// (kgb_telechargements) دست‌نخورده می‌ماند.
//
// خودکفاست (fs + pg) — هم در توسعه اجرا می‌شود و هم داخل کانتینر production
// (اگرجود pg در خروجی standalone)؛ همان الگوی scripts/migrer-json-vers-pg.mjs.
//
// اجرا :
//   در compose توسعه : docker compose exec web node scripts/charger-encyclopedie.mjs
//   روی سرور        : docker exec zibology-production node scripts/charger-encyclopedie.mjs
//   از میزبان (dev)  : DATABASE_URL=postgresql://zibology:…@127.0.0.1:5432/zibology node scripts/charger-encyclopedie.mjs
//
// بعد از افزودن/ویرایش هر فایل data/encyclopedie/*.json این اسکریپت را اجرا
// کنید تا دسته‌ها/فرمول‌ها/مواد/پیوندها/مراجع به‌روز شوند.
//
// ⚠️ DDL و SQL این اسکریپت آینۀ lib/db.ts و lib/encyclopedie.ts
//    (chargerEncyclopedieEnPg) است — اگر منطق تغییر کرد، هر دو را با هم
//    به‌روز کنید (قرارداد مشابه migrer-json-vers-pg.mjs).

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import pgModule from "pg";

const { Client } = pgModule;
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.join(__dirname, "..");
const DATA = path.join(RACINE, "data", "encyclopedie");

/* ------------------- DDL (کپی دقیق lib/db.ts — فقط kgb_*) ------------------ */

const DDL = `
CREATE TABLE IF NOT EXISTS kgb_categories (
  slug     text PRIMARY KEY,
  parent   text,
  titre    text NOT NULL,
  doc      jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS kgb_categories_parent ON kgb_categories (parent);

CREATE TABLE IF NOT EXISTS kgb_formulations (
  slug      text PRIMARY KEY,
  categorie text NOT NULL,
  publie    boolean NOT NULL DEFAULT false,
  modifie_le bigint NOT NULL,
  doc       jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS kgb_formulations_categorie ON kgb_formulations (categorie);
CREATE INDEX IF NOT EXISTS kgb_formulations_publie ON kgb_formulations (publie);

CREATE TABLE IF NOT EXISTS kgb_ingredients (
  slug      text PRIMARY KEY,
  inci      text,
  cas       text,
  publie    boolean NOT NULL DEFAULT false,
  modifie_le bigint NOT NULL,
  doc       jsonb NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS kgb_ingredients_inci ON kgb_ingredients (inci) WHERE inci IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS kgb_ingredients_cas ON kgb_ingredients (cas) WHERE cas IS NOT NULL;
CREATE INDEX IF NOT EXISTS kgb_ingredients_publie ON kgb_ingredients (publie);

CREATE TABLE IF NOT EXISTS kgb_formulation_ingredients (
  formulation text NOT NULL,
  ingredient  text NOT NULL,
  pourcentage text NOT NULL,
  phase       text,
  role        text,
  PRIMARY KEY (formulation, ingredient)
);
CREATE INDEX IF NOT EXISTS kgb_fi_ingredient ON kgb_formulation_ingredients (ingredient);

CREATE TABLE IF NOT EXISTS kgb_references (
  id      text PRIMARY KEY,
  entite  text NOT NULL,
  source  text NOT NULL,
  titre   text NOT NULL,
  url     text,
  annee   integer,
  ordre   integer NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS kgb_references_entite ON kgb_references (entite);

CREATE TABLE IF NOT EXISTS kgb_telechargements (
  id        text PRIMARY KEY,
  type      text NOT NULL,
  slug      text NOT NULL,
  telephone text NOT NULL,
  instant   bigint NOT NULL
);
CREATE INDEX IF NOT EXISTS kgb_dl_slug ON kgb_telechargements (slug);
CREATE INDEX IF NOT EXISTS kgb_dl_tel ON kgb_telechargements (telephone);
`;

/* ------------------------------- دادهٔ منبع ------------------------------- */

/* خواندن سخت‌گیر : خطای تجزیه = توقف کل همگام‌سازی — تا فایل خراب هرگز
   باعث پاک‌شدن ردیف‌های سالم دیتابیس نشود (قرارداد «آینۀ دقیق منبع»). */
function lireJsonStrict(nom) {
  const brut = fs.readFileSync(path.join(DATA, nom), "utf8").replace(/^\uFEFF/, "").trim();
  if (!brut) throw new Error(`${nom} خالی است — همگام‌سازی لغو شد.`);
  return JSON.parse(brut);
}

async function main() {
  if (!process.env.DATABASE_URL) {
    console.error("✘ DATABASE_URL تعریف نشده است.");
    console.error("  داخل کانتینر اجرا کنید (که .env را به ارث می‌برد) :");
    console.error("    docker exec zibology-production node scripts/charger-encyclopedie.mjs");
    console.error("    docker compose exec web node scripts/charger-encyclopedie.mjs");
    process.exit(1);
  }

  let cats, formulations, ingredients;
  try {
    cats = lireJsonStrict("categories-formulations.json");
    formulations = lireJsonStrict("formulations.json");
    ingredients = lireJsonStrict("ingredients.json");
  } catch (e) {
    console.error(`✘ منبع دانشنامه خواندنی نیست — همگام‌سازی لغو شد : ${e.message}`);
    process.exit(1);
  }
  const slugsFormulations = formulations.map((f) => f.slug);
  const slugsIngredients = ingredients.map((i) => i.slug);
  const slugsCategories = cats.flatMap((c) => [c.slug, ...(c.sousCategories ?? []).map((sc) => `${c.slug}/${sc.slug}`)]);
  const idsReferences = [
    ...formulations.flatMap((f) => (f.references ?? []).map((_, idx) => `f:${f.slug}:${idx}`)),
    ...ingredients.flatMap((i) => (i.references ?? []).map((_, idx) => `i:${i.slug}:${idx}`)),
  ];
  const ensembleIngredients = new Set(slugsIngredients);

  const client = new Client({ connectionString: process.env.DATABASE_URL });
  await client.connect();

  try {
    await client.query(DDL);

    /* کل همگام‌سازی در «یک» تراکنش — شکست در هر نقطه همه‌چیز را
       برمی‌گرداند : نیمه‌همگام‌شده وجود ندارد. */
    await client.query("BEGIN");

    let categories = 0;
    for (const c of cats) {
      await client.query(
        "INSERT INTO kgb_categories (slug, parent, titre, doc) VALUES ($1, NULL, $2, $3) " +
          "ON CONFLICT (slug) DO UPDATE SET titre = $2, doc = $3",
        [c.slug, c.titre, JSON.stringify(c)],
      );
      categories++;
      for (const sc of c.sousCategories ?? []) {
        await client.query(
          "INSERT INTO kgb_categories (slug, parent, titre, doc) VALUES ($1, $2, $3, $4) " +
            "ON CONFLICT (slug) DO UPDATE SET titre = $3, doc = $4",
          [`${c.slug}/${sc.slug}`, c.slug, sc.titre, JSON.stringify(sc)],
        );
        categories++;
      }
    }

    let liens = 0;
    let refs = 0;
    for (const f of formulations) {
      const modifie = Date.parse(f.revision?.derniereRevision ?? "") || Date.now();
      await client.query(
        "INSERT INTO kgb_formulations (slug, categorie, publie, modifie_le, doc) VALUES ($1, $2, $3, $4, $5) " +
          "ON CONFLICT (slug) DO UPDATE SET categorie = $2, publie = $3, modifie_le = $4, doc = $5",
        [f.slug, f.categorie, Boolean(f.publie), modifie, JSON.stringify(f)],
      );
      for (const phase of f.phases ?? []) {
        for (const ing of phase.ingredients ?? []) {
          if (!ing.slug || !ensembleIngredients.has(ing.slug)) continue;
          await client.query(
            "INSERT INTO kgb_formulation_ingredients (formulation, ingredient, pourcentage, phase, role) VALUES ($1, $2, $3, $4, $5) " +
              "ON CONFLICT (formulation, ingredient) DO UPDATE SET pourcentage = $3, phase = $4, role = $5",
            [f.slug, ing.slug, String(ing.pourcentage ?? ""), String(phase.nom ?? ""), String(ing.role ?? "")],
          );
          liens++;
        }
      }
      for (const [idx, r] of (f.references ?? []).entries()) {
        await client.query(
          "INSERT INTO kgb_references (id, entite, source, titre, url, annee, ordre) VALUES ($1, $2, $3, $4, $5, $6, $7) " +
            "ON CONFLICT (id) DO UPDATE SET source = $3, titre = $4, url = $5, annee = $6, ordre = $7",
          [`f:${f.slug}:${idx}`, `formulation:${f.slug}`, r.source, r.titre, r.url ?? null, r.annee ?? null, idx],
        );
        refs++;
      }
    }

    for (const ing of ingredients) {
      const modifie = Date.parse(ing.revision?.derniereRevision ?? "") || Date.now();
      await client.query(
        "INSERT INTO kgb_ingredients (slug, inci, cas, publie, modifie_le, doc) VALUES ($1, $2, $3, $4, $5, $6) " +
          "ON CONFLICT (slug) DO UPDATE SET inci = $2, cas = $3, publie = $4, modifie_le = $5, doc = $6",
        [ing.slug, ing.inci ?? null, ing.cas ?? null, Boolean(ing.publie), modifie, JSON.stringify(ing)],
      );
      for (const [idx, r] of (ing.references ?? []).entries()) {
        await client.query(
          "INSERT INTO kgb_references (id, entite, source, titre, url, annee, ordre) VALUES ($1, $2, $3, $4, $5, $6, $7) " +
            "ON CONFLICT (id) DO UPDATE SET source = $3, titre = $4, url = $5, annee = $6, ordre = $7",
          [`i:${ing.slug}:${idx}`, `ingredient:${ing.slug}`, r.source, r.titre, r.url ?? null, r.annee ?? null, idx],
        );
        refs++;
      }
    }

    /* پاکسازی ردیف‌های منبعِ حذف‌شده — قرارداد «آینۀ دقیق منبع» : هر ردیف
       kgb_* که در JSON نیست حذف می‌شود (فرمول، ماده، دسته، مرجع، پیوندِ هر
       دو طرف). kgb_telechargements تاریخی است و دست نمی‌خورد. */
    const purges = { liens: 0, formulations: 0, ingredients: 0, categories: 0, references: 0 };
    purges.liens = (await client.query(
      "DELETE FROM kgb_formulation_ingredients WHERE NOT (formulation = ANY($1)) OR NOT (ingredient = ANY($2))",
      [slugsFormulations, slugsIngredients],
    )).rowCount;
    purges.formulations = (await client.query("DELETE FROM kgb_formulations WHERE NOT (slug = ANY($1))", [slugsFormulations])).rowCount;
    purges.ingredients = (await client.query("DELETE FROM kgb_ingredients WHERE NOT (slug = ANY($1))", [slugsIngredients])).rowCount;
    purges.categories = (await client.query("DELETE FROM kgb_categories WHERE NOT (slug = ANY($1))", [slugsCategories])).rowCount;
    purges.references = (await client.query("DELETE FROM kgb_references WHERE NOT (id = ANY($1))", [idsReferences])).rowCount;

    await client.query("COMMIT");

    console.log("📚 بارگذاری دانشنامۀ تخصصی — انجام شد :");
    console.log(`     دسته‌ها           : ${categories}`);
    console.log(`     فرمولاسیون‌ها     : ${formulations.length}`);
    console.log(`     مواد اولیه        : ${ingredients.length}`);
    console.log(`     پیوند مواد↔فرمول  : ${liens}`);
    console.log(`     مراجع             : ${refs}`);
    if (Object.values(purges).some((n) => n > 0)) {
      console.log(`     پاک‌سازی stale    : ${JSON.stringify(purges)}`);
    }

    const { rows: dl } = await client.query("SELECT count(*)::int AS total FROM kgb_telechargements");
    console.log(`\n  📊 آمار دانلود ثبت‌شده : ${dl[0]?.total ?? 0} (kgb_telechargements دست‌نخورده)\n`);
  } catch (e) {
    try {
      await client.query("ROLLBACK");
    } catch { /* اتصال احتمالاً قطع شده — خطای اصلی مهم‌تر است */ }
    throw e;
  } finally {
    await client.end();
  }
}

main().catch((e) => {
  console.error("\n✘ بارگذاری ناموفق :", e instanceof Error ? e.message : e);
  process.exit(1);
});
