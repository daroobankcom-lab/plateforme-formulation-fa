#!/usr/bin/env node
// scripts/audit-schema-consistency.mjs — تست رگرسیونِ سازگاری اسکیمای PostgreSQL.
//
// چرا این تست وجود دارد (ممیزی 2026-11) : DDL پروژه در سه جا تکرار شده است
// (lib/db.ts — مقداردهندهٔ ران‌تایم، scripts/migrer-json-vers-pg.mjs و
// scripts/charger-encyclopedie.mjs — ابزارهای عملیاتی). یک بار این تکرار
// باعث «drift» شد: ایندکس otp_codes_expire فقط در migrer بود و دیتابیسِ
// راه‌اندازی‌شده با app آن را نداشت (DELETE کدهای منقضی → Seq Scan).
//
// این تست بدون دیتابیس اجرا می‌شود (خواندن/مقایسهٔ متن) و سه قرارداد را
// قفل می‌کند :
//   ۱) هر جدول/ایندکسی که migrer می‌سازد، در DDL ران‌تایم lib/db.ts هست؛
//   ۲) DDL دانشنامه در charger-encyclopedie.mjs آینۀ دقیق بخش kgb در lib/db.ts است؛
//   ۳) هر نام قاعده‌ای که در کد `tentative("…")` صدا زده می‌شود در REGLES
//      تعریف شده است (کلید ناشناخته = سقوط بی‌صدا روی قاعدهٔ پیش‌فرضِ
//      سهل‌گیرانه‌تر — همان اتفاق kgb-download).
//
// اجرا : npm run test:schema  (خروجی غیرصفر = ناسازگاری)

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const RACINE = path.join(__dirname, "..");

const lire = (p) => fs.readFileSync(path.join(RACINE, p), "utf8");

function extraireDdl(source) {
  const m = source.match(/const DDL = `([\s\S]*?)`;/);
  if (!m) throw new Error("بلوک DDL یافت نشد");
  return m[1];
}

const norm = (s) => s.replace(/\s+/g, " ").trim();

function tablesDe(ddl) {
  const out = new Map();
  // پرانتز یک-سطحی تودرتو (مثل PRIMARY KEY (a, b)) پشتیبانی می‌شود؛
  // تعریف تا سمی‌کالنِ پایانی خوانده می‌شود (سمی‌کالن‌ها مانعِ انکِر قبلی بودند).
  for (const m of ddl.matchAll(/CREATE TABLE IF NOT EXISTS (\w+)\s*\(((?:[^()]|\([^()]*\))*)\)\s*;/g)) {
    out.set(m[1], norm(m[2]));
  }
  return out;
}

function indexDe(ddl) {
  const out = new Map();
  for (const m of ddl.matchAll(/CREATE (?:UNIQUE )?INDEX IF NOT EXISTS (\w+)\s+ON\s+([^;]+);/g)) {
    out.set(m[1], norm(`ON ${m[2]}`));
  }
  return out;
}

let echecs = 0;
const verif = (cond, message) => {
  if (cond) {
    console.log(`  ✔ ${message}`);
  } else {
    echecs++;
    console.error(`  ✘ ${message}`);
  }
};

console.log("=== ۱) migrer-json-vers-pg.mjs ⊆ lib/db.ts (جداول و ایندکس‌ها) ===");
const ddlDb = extraireDdl(lire("lib/db.ts"));
const ddlMigrer = extraireDdl(lire("scripts/migrer-json-vers-pg.mjs"));
const tDb = tablesDe(ddlDb);
const tMigrer = tablesDe(ddlMigrer);
const iDb = indexDe(ddlDb);
const iMigrer = indexDe(ddlMigrer);

for (const [nom, def] of tMigrer) {
  verif(tDb.get(nom) === def, `جدول ${nom} — تعریف یکسان در lib/db.ts`);
}
for (const nom of [...tDb.keys()].filter((k) => !k.startsWith("kgb_"))) {
  verif(tMigrer.has(nom), `جدول ${nom} — در migrer هم هست (تکمیل بودجهٔ دامنه)`);
}
for (const [nom, def] of iMigrer) {
  verif(iDb.get(nom) === def, `ایندکس ${nom} — در lib/db.ts موجود و یکسان`);
}

console.log("\n=== ۲) charger-encyclopedie.mjs (kgb_*) ≡ lib/db.ts (kgb_*) ===");
const ddlCharger = extraireDdl(lire("scripts/charger-encyclopedie.mjs"));
const tCharger = tablesDe(ddlCharger);
const iCharger = indexDe(ddlCharger);
const tDbKgb = new Map([...tDb].filter(([k]) => k.startsWith("kgb_")));
const iDbKgb = new Map([...iDb].filter(([k]) => k.startsWith("kgb_")));

for (const [nom, def] of tDbKgb) {
  verif(tCharger.get(nom) === def, `جدول ${nom} — آینۀ دقیق`);
}
for (const [nom] of tCharger) {
  verif(tDbKgb.has(nom), `جدول ${nom} — خارج از kgb پنهان نمانده`);
}
for (const [nom, def] of iDbKgb) {
  verif(iCharger.get(nom) === def, `ایندکس ${nom} — آینۀ دقیق`);
}
for (const [nom, def] of iCharger) {
  verif(iDbKgb.get(nom) === def, `ایندکس ${nom} — در lib/db.ts هم هست`);
}

console.log("\n=== ۳) قواعد rate-limit : هر کلید استفاده‌شده باید در REGLES باشد ===");
const rl = lire("lib/rate-limit.ts");
const regles = new Set(
  [...rl.matchAll(/^\s{2}(?:"([\w-]+)"|([\w-]+))\s*:\s*\{/gm)].map((m) => m[1] || m[2]),
);
// کال‌سایت‌ها: فقط لیترال رشته‌ای — نام‌های داینامیک در پروژه وجود ندارد.
const fichiers = [];
const marcher = (d) => {
  for (const e of fs.readdirSync(path.join(RACINE, d), { withFileTypes: true })) {
    if (e.name === "node_modules" || e.name === ".next") continue;
    const p = `${d}/${e.name}`;
    if (e.isDirectory()) marcher(p);
    else if (/\.(ts|tsx)$/.test(e.name)) fichiers.push(p);
  }
};
marcher("app");
marcher("lib");
const utilisees = new Map();
for (const f of fichiers) {
  const src = lire(f);
  for (const m of src.matchAll(/tentative\(\s*"([\w-]+)"/g)) {
    if (!utilisees.has(m[1])) utilisees.set(m[1], f);
  }
}
for (const [nom, f] of utilisees) {
  verif(regles.has(nom), `قاعدهٔ "${nom}" (${f}) در REGLES تعریف شده است`);
}

console.log(
  echecs === 0
    ? "\n✅ سازگاری اسکیما و قواعد — همهٔ قراردادها برقرار است."
    : `\n❌ ${echecs} مورد ناسازگار — DDL/REGLES را هم‌تراز کنید.`,
);
process.exit(echecs === 0 ? 0 : 1);
