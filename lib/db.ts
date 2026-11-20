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
