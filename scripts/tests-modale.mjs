#!/usr/bin/env node
/**
 * tests-modale.mjs — تست رفتاری پنجرهٔ ورود/ثبت‌نام (مودال) و فرم مشترک.
 *
 * کامپوننت‌های TSX همان لحظه با tsc کامپایل و در محیط jsdom با React
 * واقعی رندر می‌شوند؛ سپس رفتارهای خواسته‌شده بررسی می‌گردد:
 *   • باز شدن مودال + قفل اسکرول بدنه ;
 *   • بستن با Esc / کلیک روی فضای بیرونی / دکمهٔ × ;
 *   • بسته‌نشدن با کلیک داخل فرم ;
 *   • بازگشت وضعیت اسکرول پس از بستن + ریست کامل فرم در باز شدن مجدد ;
 *   • اعتبارسنجی فیلد واحد (شمارهٔ ایران یا ایمیل) بدون ارسال هیچ
 *     درخواستی وقتی ورودی نامعتبر است ;
 *   • فراخوانی /api/otp/send فقط با ورودی معتبر و مخاطبِ نرمال‌شده
 *     (شمارهٔ 09… یا ایمیل کوچک‌شده) ;
 *   • نمایش پیام اختصاصی وقتی سرور SMS_NON_CONFIGURE یا
 *     EMAIL_NON_CONFIGURE برمی‌گرداند ;
 *   • محتوای درست درخواست تأیید (contact + code — فرم یک‌مرحله‌ای نام
 *     نمی‌پرسد؛ نام از پروفایل تکمیل می‌شود).
 *
 * اجرا : node scripts/tests-modale.mjs  (jsdom از devDependencies)
 */
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const racine = process.cwd();
const require = createRequire(import.meta.url);
/* خروجی کامپایل داخل node_modules/.cache — هم gitignore است، هم رزولوشن
   require های compiled (مثل «react») به node_modules اصلی پروژه می‌رسد. */
const temporaire = path.join(racine, "node_modules", ".cache", "tests-modale");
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

console.log("\n=== Tests comportementaux — ModaleConnexion + FormulaireAuth ===\n");

/* ---------- کامپایل TSX همان لحظه (الگوی tests-auth.mjs) ---------- */
console.log("[0] Compilation des composants (tsc --jsx react-jsx)");
try {
  execFileSync(
    process.execPath,
    [
      path.join(racine, "node_modules", "typescript", "bin", "tsc"),
      path.join(racine, "components", "ModaleConnexion.tsx"),
      path.join(racine, "components", "FormulaireAuth.tsx"),
      "--outDir", temporaire,
      "--jsx", "react-jsx",
      "--module", "commonjs",
      "--target", "es2022",
      "--skipLibCheck",
      "--esModuleInterop",
      "--moduleResolution", "node",
    ],
    { stdio: "pipe" },
  );
} catch (e) {
  console.error("  ✘ compilation impossible :", e.stdout?.toString() || e.message);
  process.exit(1);
}

/* ---------- محیط jsdom + React ---------- */
const { JSDOM } = require("jsdom");
const dom = new JSDOM("<!doctype html><html><body><div id=\"racine\"></div></body></html>", {
  url: "http://localhost:3000/login",
  pretendToBeVisual: true,
});
global.window = dom.window;
global.document = dom.window.document;
/* navigator در Node ≥ 21 فقط getter است — با defineProperty جایگزین می‌شود. */
try {
  Object.defineProperty(globalThis, "navigator", {
    value: dom.window.navigator,
    configurable: true,
    writable: true,
  });
} catch {
  /* navigator بومی Node هم برای رندر کافی است. */
}
global.Event = dom.window.Event;
global.KeyboardEvent = dom.window.KeyboardEvent;
global.MouseEvent = dom.window.MouseEvent;
globalThis.IS_REACT_ACT_ENVIRONMENT = true;
/* react/jsx-runtime و خود react از node_modules اصلی پروژه */
const react = require(path.join(racine, "node_modules", "react"));
const { createRoot } = require(path.join(racine, "node_modules", "react-dom", "client"));
const { act } = react;
const ModaleConnexion = require(path.join(temporaire, "ModaleConnexion.js")).default;

const $ = (sel) => document.querySelector(sel);
const racineReact = document.getElementById("racine");

/* ثبت فراخوانی‌های fetch — پاسخ قابل تنظیم */
let appels = [];
let reponseFetch = { status: 200, body: { ok: true, expireEnS: 600, renvoiApresS: 90 } };
global.fetch = async (url, options = {}) => {
  appels.push({ url, method: options.method, body: options.body ? JSON.parse(options.body) : null });
  return {
    ok: reponseFetch.status >= 200 && reponseFetch.status < 300,
    status: reponseFetch.status,
    json: async () => reponseFetch.body,
  };
};

let fermetures = 0;
let root = null;
function rendre(ouvert) {
  act(() => {
    if (!root) root = createRoot(racineReact);
    root.render(
      react.createElement(ModaleConnexion, {
        ouvert,
        onFermer: () => {
          fermetures += 1;
        },
      }),
    );
  });
}

/* تایپ در اینپوت کنترل‌شدهٔ React (ستِکنندهٔ بومی لازم است) */
function ecrire(input, valeur) {
  const setter = Object.getOwnPropertyDescriptor(dom.window.HTMLInputElement.prototype, "value").set;
  act(() => {
    setter.call(input, valeur);
    input.dispatchEvent(new dom.window.Event("input", { bubbles: true }));
  });
}
function soumettreFormulaire() {
  const form = document.querySelector(".otp-modal form");
  act(() => {
    form.dispatchEvent(new dom.window.Event("submit", { bubbles: true, cancelable: true }));
  });
}

/* ---------- ۱) باز شدن: مودال موجود + قفل اسکرول ---------- */
console.log("[1] باز شدن مودال");
fermetures = 0;
rendre(true);
t("پنجرهٔ گفت‌وگو رندر می‌شود (role=dialog)", Boolean($(".otp-modal[role='dialog']")));
t("پشتیبان تمام‌صفحه موجود است", Boolean($(".otp-modal-backdrop")));
t("مودال با پورتال مستقیم روی body سوار می‌شود (نه داخل header — ریشهٔ چسبیدن به بالا)", $(".otp-modal-backdrop")?.parentElement === document.body);
t("اسکرول بدنه هنگام باز بودن قفل است", document.body.style.overflow === "hidden");
t("فرم یک‌مرحله‌ای — فقط یک فیلد (موبایل یا ایمیل)", document.querySelectorAll(".otp-modal .field input").length === 1);
t("برچسب فیلد واحد: موبایل یا ایمیل", Boolean(document.body.textContent.includes("شمارهٔ موبایل یا ایمیل خود را وارد کنید")));
t("فیلد نام و نام خانوادگی حذف شده است", !document.getElementById("auth-champ-nom"));

/* ---------- ۲) بستن با Esc + بازگشت اسکرول ---------- */
console.log("[2] بستن با Escape");
act(() => {
  dom.window.dispatchEvent(new dom.window.KeyboardEvent("keydown", { key: "Escape" }));
});
t("Esc پنجره را می‌بندد", fermetures === 1);
rendre(false);
t("پس از بستن، مودال از DOM حذف می‌شود", !$(".otp-modal"));
t("پس از بستن، اسکرول بدنه آزاد می‌شود", document.body.style.overflow !== "hidden");

/* ---------- ۳) کلیک بیرون می‌بندد، کلیک داخل نه ---------- */
console.log("[3] کلیک بیرون / داخل");
fermetures = 0;
rendre(true);
act(() => {
  $(".otp-modal-backdrop").dispatchEvent(
    new dom.window.MouseEvent("mousedown", { bubbles: true }),
  );
});
t("کلیک روی فضای بیرونی می‌بندد", fermetures === 1);
fermetures = 0;
act(() => {
  $(".otp-modal").dispatchEvent(new dom.window.MouseEvent("mousedown", { bubbles: true }));
});
t("کلیک داخل فرم نمی‌بندد", fermetures === 0);
act(() => {
  $('.otp-modal__close').dispatchEvent(new dom.window.MouseEvent("click", { bubbles: true }));
});
t("دکمهٔ × می‌بندد", fermetures === 1);

/* ---------- ۴) اعتبارسنجی: ورودی نامعتبر = هیچ درخواستی ---------- */
console.log("[4] اعتبارسنجی فیلدها");
fermetures = 0;
appels = [];
rendre(true);
soumettreFormulaire();
t("فرم خالی → خطای فیلد واحد نمایش داده می‌شود", document.body.textContent.includes("شمارهٔ موبایل یا ایمیل معتبر نیست"));
t("هیچ درخواستی ارسال نمی‌شود", appels.length === 0);

const champs = document.querySelectorAll(".otp-modal .field input");
ecrire(champs[0], "12345"); /* نه موبایل است نه ایمیل */
soumettreFormulaire();
t("ورودی نامعتبر → خطا زیر فیلد", Boolean(document.body.textContent.includes("شمارهٔ موبایل یا ایمیل معتبر نیست")));
t("هنوز هیچ درخواستی ارسال نشده", appels.length === 0);

ecrire(champs[0], "abc@dom"); /* ایمیل ناقص */
soumettreFormulaire();
t("ایمیل ناقص هم رد می‌شود", appels.length === 0 && Boolean(document.body.textContent.includes("شمارهٔ موبایل یا ایمیل معتبر نیست")));

/* ---------- ۵) ورودی معتبر → درخواست با شمارهٔ نرمال‌شده ---------- */
console.log("[5] ارسال کد با ورودی معتبر");
ecrire(champs[0], "+98 912 345 6789");
soumettreFormulaire();
await act(async () => {});
t("یک درخواست به /api/otp/send", appels.length === 1 && appels[0].url === "/api/otp/send");
t("شمارهٔ نرمال‌شده به‌عنوان «contact» ارسال می‌شود (09123456789)", appels[0]?.body?.contact === "09123456789");
t("مقصد but=login", appels[0]?.body?.but === "login");
t("رفتن به مرحلهٔ کد (فیلد one-time-code)", Boolean($('.otp-modal input[autocomplete="one-time-code"]')));

/* ایمیل معتبر → نرمال‌شده (حروف کوچک) */
rendre(false);
rendre(true);
appels = [];
const champEmail = document.querySelector(".otp-modal .field input");
ecrire(champEmail, "  Sara@Example.COM ");
soumettreFormulaire();
await act(async () => {});
t("ایمیل به‌عنوان contact نرمال‌شده ارسال می‌شود (sara@example.com)", appels[0]?.body?.contact === "sara@example.com");
t("ایمیل هم به مرحلهٔ کد می‌رود", Boolean($('.otp-modal input[autocomplete="one-time-code"]')));

/* ---------- ۶) خطای SMS_NON_CONFIGURE → پیام اختصاصی ---------- */
console.log("[6] پیام اختصاصی سرویس غیرفعال (پیامک/ایمیل)");
appels = [];
reponseFetch = { status: 503, body: { error: "ارسال کد در حال حاضر فعال نیست", code: "SMS_NON_CONFIGURE" } };
rendre(false);
rendre(true);
const champs2 = document.querySelectorAll(".otp-modal .field input");
ecrire(champs2[0], "09123456789");
soumettreFormulaire();
await act(async () => {});
t("پیام «فعال نیست» نمایش داده می‌شود", Boolean(document.body.textContent.includes("فعال نیست")));
t("به مرحلهٔ کد نمی‌رود", !$('.otp-modal input[autocomplete="one-time-code"]'));

/* همان رفتار برای EMAIL_NON_CONFIGURE */
rendre(false);
rendre(true);
reponseFetch = { status: 503, body: { error: "ارسال کد در حال حاضر فعال نیست", code: "EMAIL_NON_CONFIGURE" } };
const champEmail2 = document.querySelector(".otp-modal .field input");
ecrire(champEmail2, "sara@example.com");
soumettreFormulaire();
await act(async () => {});
t("EMAIL_NON_CONFIGURE هم پیام «فعال نیست» می‌گیرد", Boolean(document.body.textContent.includes("فعال نیست")));
t("به مرحلهٔ کد نمی‌رود", !$('.otp-modal input[autocomplete="one-time-code"]'));

/* ---------- ۷) تأیید کد: محتوای درخواست ---------- */
console.log("[7] تأیید کد");
appels = [];
reponseFetch = { status: 200, body: { ok: true, expireEnS: 600, renvoiApresS: 90 } };
rendre(false);
rendre(true);
const champs3 = document.querySelectorAll(".otp-modal .field input");
ecrire(champs3[0], "09123456789");
soumettreFormulaire();
await act(async () => {});
t("رسیدن به مرحلهٔ کد", Boolean($('.otp-modal input[autocomplete="one-time-code"]')));
ecrire($('.otp-modal input[autocomplete="one-time-code"]'), "54321");
appels = [];
reponseFetch = { status: 400, body: { error: "کد واردشده صحیح نیست." } };
act(() => {
  document.querySelector(".otp-modal form").dispatchEvent(
    new dom.window.Event("submit", { bubbles: true, cancelable: true }),
  );
});
await act(async () => {});
t("درخواست به /api/auth/otp", appels.length === 1 && appels[0].url === "/api/auth/otp");
t("contact + code ارسال می‌شود (فرم یک‌مرحله‌ای، بدون nom)", appels[0]?.body?.contact === "09123456789" && appels[0]?.body?.code === "54321");
t("nom در درخواست تأیید نیست (نام از پروفایل تکمیل می‌شود)", appels[0]?.body?.nom === undefined);
t("خطای کد نمایش داده می‌شود", Boolean(document.body.textContent.includes("کد واردشده صحیح نیست")));

/* ---------- ۸) باز شدن مجدد = فرم تازه ---------- */
console.log("[8] ریست کامل در باز شدن مجدد");
rendre(false);
rendre(true);
const champs4 = document.querySelectorAll(".otp-modal .field input");
t("فیلدها خالی‌اند", Array.from(champs4).every((c) => c.value === ""));
t("خطاهای قبلی پاک شده‌اند", !document.body.textContent.includes("کد واردشده صحیح نیست"));

console.log(`\n=== ${ok} test(s) ok, ${ko} échec(s) ===`);
process.exit(ko ? 1 : 0);
