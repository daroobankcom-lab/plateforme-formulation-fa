#!/usr/bin/env node
/**
 * tests-otp-production.mjs — تست گارد ایمنی OTP در حالت production.
 *
 * بازتولید دقیق خطایی که روی سرور رخ می‌دهد: در production (NODE_ENV=
 * production) اگر SMS_MODE و شناسه‌های ملی پیامک تنظیم نشده باشند،
 * هستهٔ OTP «موفق‌نماییِ» ارسال را ممنوع می‌کند و درخواست با ۵۰۳ +
 * کد SMS_NON_CONFIGURE رد می‌شود (هرگز موفقیت جعلی نمایش داده نمی‌شود).
 *
 * همین‌جا راه‌های فعال‌سازی هم تست می‌شوند:
 *   • SMS_MODE=dev صریح → ارسال مجاز (کد فقط در لاگ سرور) ;
 *   • SMS_MODE=live بدون MELLI_FROM → خطای روشن پیکربندی (۵۰۲، بدون شبکه).
 *
 * نیازها : DATABASE_URL روی یک PostgreSQL تست (مثل embedded 5433) و
 * AUTH_SECRET. اجرا : node scripts/tests-otp-production.mjs
 */
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const racine = process.cwd();
const require = createRequire(import.meta.url);
/* خروجی کامپایل داخل node_modules/.cache — هم gitignore است، هم رزولوشن
   require های compiled (مثل «pg») به node_modules اصلی پروژه می‌رسد. */
const temporaire = path.join(racine, "node_modules", ".cache", "tests-otp-production");
fs.mkdirSync(temporaire, { recursive: true });

let ok = 0;
let ko = 0;
function t(nom, condition, extra = "") {
  if (condition) {
    ok += 1;
    console.log(`  ✔ ${nom}${extra ? "  — " + extra : ""}`);
  } else {
    ko += 1;
    console.log(`  ✘ ${nom}  — ${extra || "échec"}`);
  }
}

console.log("\n=== Tests OTP — garde production (SMS_MODE / MELLI_*) ===\n");

if (!process.env.DATABASE_URL) {
  console.error("✘ DATABASE_URL لازم است (مثلاً postgresql://zibology:pgverify@127.0.0.1:5433/zibology)");
  process.exit(1);
}

/* ---------- کامپایل TypeScript همان لحظه (الگوی tests-auth.mjs) ---------- */
console.log("[0] Compilation de lib/otp.ts + lib/db.ts + lib/sms.ts");
let otp;
let sms;
try {
  execFileSync(
    process.execPath,
    [
      path.join(racine, "node_modules", "typescript", "bin", "tsc"),
      path.join(racine, "lib", "otp.ts"),
      path.join(racine, "lib", "db.ts"),
      path.join(racine, "lib", "sms.ts"),
      "--outDir", temporaire,
      "--module", "commonjs",
      "--target", "es2022",
      "--skipLibCheck",
      "--esModuleInterop",
    ],
    { stdio: "pipe" },
  );
  otp = require(path.join(temporaire, "otp.js"));
  sms = require(path.join(temporaire, "sms.js"));
} catch (e) {
  console.error("  ✘ compilation impossible :", e.stdout?.toString() || e.message);
  process.exit(1);
}



/* ---------- پاک‌سازی جداول OTP — تست هرمتیک و تکرارپذیر ---------- */
{
  const { Client } = require(path.join(racine, "node_modules", "pg"));
  const c = new Client({ connectionString: process.env.DATABASE_URL });
  await c.connect();
  /* در پایگاه تازه جداول هنوز ساخته نشده‌اند — نخستین demanderCode آنها را
     می‌سازد؛ پاک‌سازیِ قبل از آن نباید تست را بشکند. */
  for (const sql of ["DELETE FROM otp_codes", "DELETE FROM otp_envois"]) {
    try {
      await c.query(sql);
    } catch {
      /* جدول وجود ندارد — نادیده بگیر */
    }
  }
  await c.end();
}

/* ---------- ۱) بازتولید خطای سرور: production بدون پیکربندی پیامک ---------- */
console.log("[1] production بدون SMS_MODE و بدون شناسه‌ها (بازتولید خطای سرور)");
process.env.NODE_ENV = "production";
delete process.env.SMS_MODE;
delete process.env.MELLI_USERNAME;
delete process.env.MELLI_PASSWORD;
delete process.env.MELLI_FROM;
{
  const r = await otp.demanderCode("09123456789", "login");
  t("درخواست رد می‌شود (ok=false)", r.ok === false);
  t("وضعیت ۵۰۳ (خطای سرویس، نه ۵۰۰ کلی)", r.statut === 503, `statut=${r.statut}`);
  t("کد ماشین‌خوان SMS_NON_CONFIGURE", r.code === "SMS_NON_CONFIGURE");
  t("پیام فارسی برای کاربر", typeof r.erreur === "string" && r.erreur.includes("فعال نیست"));
}

/* ---------- ۱b) production بدون پیکربندی ایمیل (EMAIL_NON_CONFIGURE) ---------- */
console.log("[1b] production بدون EMAIL_MODE و بدون شناسه‌های SMTP");
delete process.env.EMAIL_MODE;
delete process.env.EMAIL_HOST;
delete process.env.EMAIL_USER;
delete process.env.EMAIL_PASS;
{
  const r = await otp.demanderCode("user@example.com", "login");
  t("درخواست ایمیلی رد می‌شود (ok=false)", r.ok === false);
  t("وضعیت ۵۰۳", r.statut === 503, `statut=${r.statut}`);
  t("کد ماشین‌خوان EMAIL_NON_CONFIGURE", r.code === "EMAIL_NON_CONFIGURE");
  t("پیام فارسی برای کاربر", typeof r.erreur === "string" && r.erreur.includes("فعال نیست"));
}

/* ---------- ۲) راه تست: SMS_MODE=dev صریح در production ---------- */
console.log("[2] production با SMS_MODE=dev صریح (حالت تست مجاز)");
process.env.SMS_MODE = "dev";
{
  const r = await otp.demanderCode("09120000001", "login");
  t("ارسال مجاز است (ok=true — کد فقط در لاگ سرور)", r.ok === true, JSON.stringify(r));
}

/* ---------- ۳) live ناقص: شناسه هست ولی خط فرستنده نه ---------- */
console.log("[3] production با SMS_MODE=live ولی بدون MELLI_FROM");
process.env.SMS_MODE = "live";
process.env.MELLI_USERNAME = "test-utilisateur";
process.env.MELLI_PASSWORD = "test-motdepasse";
delete process.env.MELLI_FROM;
{
  const r = await otp.demanderCode("09120000002", "login");
  t("درخواست رد می‌شود (ok=false)", r.ok === false);
  t("وضعیت ۵۰۲ (خطای درگاه، بی‌شبکه)", r.statut === 502, `statut=${r.statut}`);
  t("پیام دقیق دربارهٔ خط فرستنده", typeof r.erreur === "string" && r.erreur.includes("فرستنده"));
}

/* ---------- ۴) شمارهٔ نامعتبر هرگز به پیامک نمی‌رسد ---------- */
console.log("[4] شمارهٔ نامعتبر");
process.env.SMS_MODE = "dev";
{
  const r = await otp.demanderCode("12345", "login");
  t("رد با ۴۰۰", r.ok === false && r.statut === 400);
}

/* ---------- ۵) وب‌سرویس الگو (پترن) — فراخوانی درست، بدون شبکه ---------- */
console.log("[5] ارسال با الگو (MELLI_PATTERN_ID) — fetch قلابی، بدون شبکه");
process.env.SMS_MODE = "live";
process.env.MELLI_USERNAME = "utilisateur-test";
process.env.MELLI_PASSWORD = "passe-test";
process.env.MELLI_PATTERN_ID = "123456";
delete process.env.MELLI_FROM; /* با الگو، خط اختصاصی لازم نیست */
{
  const appels = [];
  const vraiFetch = global.fetch;
  global.fetch = async (url, options = {}) => {
    appels.push({ url, corps: options.body });
    return { ok: true, text: async () => JSON.stringify({ Value: 1234567890123, StrRetStatus: "Ok" }) };
  };
  const r = await sms.envoyerOtpSms("09120000003", "54321");
  global.fetch = vraiFetch;
  const corps = new URLSearchParams(appels[0]?.corps || "");
  t("endpoint الگو (BaseServiceNumber) فراخوانی می‌شود", appels[0]?.url === "https://rest.payamak-panel.com/api/SendSMS/BaseServiceNumber");
  t("bodyId = کد الگو", corps.get("bodyId") === "123456");
  t("text = خودِ کد (متغیر {0})", corps.get("text") === "54321");
  t("to = شمارهٔ گیرنده", corps.get("to") === "09120000003");
  t("با الگو، خط اختصاصی ارسال نمی‌شود (from غایب)", !corps.get("from"));
  t("موفق با via=pattern و recId", r.ok === true && r.via === "pattern" && Boolean(r.recId));
}

/* ---------- ۶) خطای الگو (مثلاً -4: هنوز تأیید نشده) → پیام فارسی ---------- */
console.log("[6] خطای الگو (کد -4)");
{
  const vraiFetch = global.fetch;
  global.fetch = async () => ({ ok: true, text: async () => JSON.stringify({ Value: -4, StrRetStatus: "Error" }) });
  const r = await sms.envoyerOtpSms("09120000004", "11111");
  global.fetch = vraiFetch;
  t("رد با پیام فارسی دربارهٔ الگو", r.ok === false && (r.erreur || "").includes("الگو"));
}

/* ---------- ۷) بدون الگو → همان مسیر متنی قبلی (SendSMS) ---------- */
console.log("[7] بدون الگو — مسیر متنی قبلی دست‌نخورده");
delete process.env.MELLI_PATTERN_ID;
process.env.MELLI_FROM = "50004001280301";
{
  const appels = [];
  const vraiFetch = global.fetch;
  global.fetch = async (url, options = {}) => {
    appels.push({ url, corps: options.body });
    return { ok: true, text: async () => JSON.stringify({ Value: 999999999999, StrRetStatus: "Ok" }) };
  };
  const r = await sms.envoyerOtpSms("09120000005", "13579", "کد ورود");
  global.fetch = vraiFetch;
  const corps = new URLSearchParams(appels[0]?.corps || "");
  t("SendSMS از خط اختصاصی فراخوانی می‌شود", appels[0]?.url === "https://rest.payamak-panel.com/api/SendSMS/SendSMS");
  t("from = خط فرستنده", corps.get("from") === "50004001280301");
  t("متن برند دو-خطی با کد", (corps.get("text") || "").includes("کد ورود : 13579"));
  t("via=texte", r.via === "texte" && r.ok === true);
}

/* بستن استخر اتصال — بدون این، فرایند تست خارج نمی‌شود (الگوی tests-securite). */
try {
  await otp.pool().end();
} catch {}

console.log(`\n=== ${ok} test(s) ok, ${ko} échec(s) ===`);
process.exit(ko ? 1 : 0);
