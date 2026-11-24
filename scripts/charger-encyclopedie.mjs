#!/usr/bin/env node
// scripts/charger-encyclopedie.mjs — بارگذاری دانشنامۀ تخصصی در PostgreSQL.
//
// اجرای idempotent : دوبار اجرا هیچ ردیف تکراری نمی‌سازد؛ ردیف‌های حذف‌شدهٔ
// منبع (JSON) از جداول kgb_* پاک می‌شوند تا دیتابیس همیشه آینۀ دقیق منبع
// باشد (منبع حقیقت = data/encyclopedie/*.json در Git).
//
// پیش‌نیاز : DATABASE_URL در محیط (یا داخل .env کانتینر).
//   • در compose توسعه : docker compose exec web node scripts/charger-encyclopedie.mjs
//   • روی سرور        : docker exec zibology-production node scripts/charger-encyclopedie.mjs
//   • از میزبان (dev)  : DATABASE_URL=postgresql://zibology:...@127.0.0.1:5432/zibology node scripts/charger-encyclopedie.mjs
//
// بعد از افزودن/ویرایش هر فایل data/encyclopedie/*.json این اسکریپت را
// اجرا کنید تا جداول kgb_* (دسته‌ها، فرمول‌ها، مواد، پیوندها، مراجع)
// به‌روز شوند. آمار دانلود (kgb_telechargements) دست‌نخورده می‌ماند.

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const racine = path.join(__dirname, "..");
const require = createRequire(path.join(racine, "package.json"));

async function main() {
  if (!process.env.DATABASE_URL) {
    console.error("✘ DATABASE_URL تعریف نشده است.");
    console.error("  اسکریپت را داخل کانتینر web اجرا کنید (که .env را به ارث می‌برد) :");
    console.error("    docker compose exec web node scripts/charger-encyclopedie.mjs");
    process.exit(1);
  }

  // کامپایل لحظه‌ای lib/encyclopedie.ts (+ lib/db.ts) به CommonJS — همان
  // الگوی scripts/creer-utilisateur-test.mjs، تا دقیقاً همان کد تولیدیِ
  // اپلیکیشن برای بارگذاری استفاده شود (نه یک پیاده‌سازی دوم).
  const sortie = path.join(racine, ".compile-tmp");
  fs.rmSync(sortie, { recursive: true, force: true });
  try {
    execFileSync(
      process.execPath,
      [
        path.join(racine, "node_modules", "typescript", "bin", "tsc"),
        path.join(racine, "lib", "encyclopedie.ts"),
        "--outDir", sortie,
        "--module", "commonjs",
        "--target", "es2022",
        "--skipLibCheck",
        "--esModuleInterop",
      ],
      { stdio: "pipe" },
    );
    const encyclopedie = require(path.join(sortie, "encyclopedie.js"));

    console.log("📚 بارگذاری دانشنامۀ تخصصی در PostgreSQL…\n");
    const stats = await encyclopedie.chargerEncyclopedieEnPg();

    console.log("  ✅ انجام شد :");
    console.log(`     دسته‌ها        : ${stats.categories}`);
    console.log(`     فرمولاسیون‌ها  : ${stats.formulations}`);
    console.log(`     مواد اولیه     : ${stats.ingredients}`);
    console.log(`     پیوند مواد↔فرمول : ${stats.liens}`);
    console.log(`     مراجع          : ${stats.references}\n`);

    const statDl = await encyclopedie.statistiquesKgb().catch(() => null);
    if (statDl) {
      console.log("  📊 آمار دانلود ثبت‌شده :");
      console.log(`     کل : ${statDl.total} (فرمول ${statDl.parType.formulation} / ماده ${statDl.parType.ingredient})`);
      for (const t of statDl.top.slice(0, 5)) {
        console.log(`     • ${t.slug} (${t.type}) : ${t.total}`);
      }
      console.log("");
    }
  } finally {
    fs.rmSync(sortie, { recursive: true, force: true });
  }
}

main().catch((e) => {
  console.error("\n✘ بارگذاری ناموفق :", e instanceof Error ? e.message : e);
  process.exit(1);
});
