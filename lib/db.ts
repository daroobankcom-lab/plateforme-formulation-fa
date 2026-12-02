// lib/db.ts — اتصال PostgreSQL : استخر اشتراکی + مقداردهی خودکار جدول‌ها
//
// نقش این لایه (مهاجرت 2026-11 از data/*.json به PostgreSQL) :
//  • یک استخر اتصال (Pool) به‌ازای هر فرایند — از globalThis تا در حالت
//    توسعه با HMR چند استخر روی هم انباشته نشود ;
//  • مقداردهی جدول‌ها یک‌بار و به‌صورت ناهمگام — CREATE TABLE IF NOT EXISTS
//    زیر قفل مشورتی (pg_advisory_xact_lock) تا دو نمونهٔ هم‌زمان روی هم
//    نیفتند ;
//  • همهٔ خواندن‌ها/نوشتن‌های ماژول‌های تراکنشی از همین استخر رد می‌شوند.
//
// متغیر محیطی لازم : DATABASE_URL (در .env — هرگز در Git).
//   نمونه : postgresql://zibology:MOTDEPASSE@db:5432/zibology
//
// مدل داده : هر جدول کلید(های) پرکاربردِ خودش را به‌صورت ستون دارد
// (ایندکس/یکتایی) و کل شیء اصلی را در ستون jsonb «doc» نگه می‌دارد.
// این انتخاب عمدی است :
//   • ساختار اشیاء دقیقاً همان قبلی می‌ماند (بدون تغییر شکل داده‌ها) ;
//   • جستجوهای پرتکرار (ایمیل، شماره، ref سبد/خرید) ایندکس‌دار می‌شوند ;
//   • چرخه‌های «خواندن → بررسی → نوشتن» با تراکنش واقعی ACID انجام
//     می‌شوند (به‌جای قفل فایلِ تک‌فرایندی قبلی).
import { Pool, type PoolClient } from "pg";

export type { PoolClient };

/** خطای راه‌انداز — بدون DATABASE_URL هیچ پرس‌وجویی نباید صادر شود. */
export function exigerDatabaseUrl(): string {
  const url = process.env.DATABASE_URL;
  if (!url || !url.trim()) {
    throw new Error(
      "DATABASE_URL تنظیم نشده است. اتصال PostgreSQL لازم است — مقدار را در .env بگذارید (نمونه در .env.example).",
    );
  }
  return url.trim();
}

type CacheGlobal = { pool?: Pool; schemaPret?: Promise<void> };

// globalThis فقط برای زنده‌ماندن استخر در HMR توسعه.
const g = globalThis as unknown as { __zibologyDb?: CacheGlobal };

/** استخر اشتراکی (یک‌بار ساخته می‌شود). */
export function pool(): Pool {
  if (!g.__zibologyDb) g.__zibologyDb = {};
  if (!g.__zibologyDb.pool) {
    g.__zibologyDb.pool = new Pool({
      connectionString: exigerDatabaseUrl(),
      max: 10,
      idleTimeoutMillis: 30_000,
      connectionTimeoutMillis: 10_000,
      application_name: "zibology",
    });
    // خطای بی‌درنگِ یک کلاینت بیکار نباید فرایند را بکشد — لاگ و ادامه.
    g.__zibologyDb.pool.on("error", (e) => {
      console.error("[db] خطای کلاینت PostgreSQL :", e instanceof Error ? e.message : e);
    });
  }
  return g.__zibologyDb.pool;
}

/* ------------------------- مقداردهی جدول‌ها ------------------------- */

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

-- شمارندهٔ سالانهٔ شماره سفارش (به‌جای اسکن بیشینه — اتمیک واقعی).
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
-- هم‌تراز با scripts/migrer-json-vers-pg.mjs : پاکسازی دوره‌ای کدهای منقضی
-- (DELETE ... WHERE expire_le <= ...) روی این ایندکس می‌نشیند، نه Seq Scan.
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

/* ---------- ایمیل‌های ارسالی از پنل مدیریت (2026-11) ----------
   هر ارسالِ مدیر به یک نشانی بیرونی این‌جا ثبت می‌شود (موضوع، گیرنده،
   زمان، وضعیت) — تاریخچهٔ قابل پیگیری، بدون ذخیرهٔ متن کامل (حریم خصوصی
   گیرنده + حجم کم). id رمزنگارانه در lib/email.ts ساخته می‌شود. */
CREATE TABLE IF NOT EXISTS emails_envoyes (
  id        text PRIMARY KEY,
  instant   bigint NOT NULL,
  destinataire text NOT NULL,
  sujet     text NOT NULL,
  doc       jsonb NOT NULL
);
CREATE INDEX IF NOT EXISTS emails_envoyes_instant ON emails_envoyes (instant);

/* ---------- دانشنامهٔ تخصصی (2026-11) : فرمولاسیون + مواد اولیه ----------
   منبع محتوا : فایل‌های JSON پوشهٔ data/encyclopedie در Git (بارگذاری idempotent با
   scripts/charger-encyclopedie.mjs)؛ جدول‌ها نقش ایندکس/جست‌وجو/آمار را
   دارند تا هزاران ماده و صدها فرمولاسیون بدون تغییر معماری قابل افزودن
   باشند. الگو همان بقیهٔ پروژه است: ستون‌های کلیدی + سند کامل در doc. */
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

/* پیوند فرمولاسیون ↔ مادهٔ اولیه (N-N با درصد/فاز/نقش). */
CREATE TABLE IF NOT EXISTS kgb_formulation_ingredients (
  formulation text NOT NULL,
  ingredient  text NOT NULL,
  pourcentage text NOT NULL,
  phase       text,
  role        text,
  PRIMARY KEY (formulation, ingredient)
);
CREATE INDEX IF NOT EXISTS kgb_fi_ingredient ON kgb_formulation_ingredients (ingredient);

/* منابع علمی هر صفحه (CIR/EWG/SCCS/مقالات). */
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

/* آمار دانلودهای پشت دروازهٔ OTP (نوع: formulation | ingredient). */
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

async function initialiserSchema(): Promise<void> {
  const client = await pool().connect();
  try {
    await client.query("BEGIN");
    // قفل مشورتی : تنها یک فرایند هم‌زمان DDL را اجرا می‌کند.
    await client.query("SELECT pg_advisory_xact_lock(941842011)");
    await client.query(DDL);
    await client.query("COMMIT");
  } catch (e) {
    try {
      await client.query("ROLLBACK");
    } catch {
      /* اتصال احتمالاً قطع شده — خطای اصلی مهم‌تر است */
    }
    throw e;
  } finally {
    client.release();
  }
}

/** وعدهٔ «جدول‌ها آماده‌اند» — یک‌بار به‌ازای فرایند. */
export function schemaPret(): Promise<void> {
  if (!g.__zibologyDb) g.__zibologyDb = {};
  if (!g.__zibologyDb.schemaPret) {
    g.__zibologyDb.schemaPret = initialiserSchema().catch((e) => {
      // شکست مقداردهی نباید کش شود : تلاش بعدی دوباره امتحان می‌کند.
      g.__zibologyDb!.schemaPret = undefined;
      throw e;
    });
  }
  return g.__zibologyDb.schemaPret;
}

/** پرس‌وجوی ساده — همیشه بعد از آماده‌شدن جدول‌ها. */
export async function query<T = Record<string, unknown>>(
  texte: string,
  parametres: unknown[] = [],
): Promise<T[]> {
  await schemaPret();
  const r = await pool().query(texte, parametres as never[]);
  return r.rows as T[];
}

/**
 * تراکنش — برای هر چرخهٔ «خواندن → بررسی → نوشتن» که باید اتمیک باشد.
 * معادلِ قدیمیِ `modifierJson` با قفل فایل، ولی این‌بار با ACID واقعی.
 */
export async function avecTransaction<T>(corps: (client: PoolClient) => Promise<T>): Promise<T> {
  await schemaPret();
  const client = await pool().connect();
  try {
    await client.query("BEGIN");
    const resultat = await corps(client);
    await client.query("COMMIT");
    return resultat;
  } catch (e) {
    try {
      await client.query("ROLLBACK");
    } catch {
      /* اتصال احتمالاً قطع شده — خطای اصلی مهم‌تر است */
    }
    throw e;
  } finally {
    client.release();
  }
}
