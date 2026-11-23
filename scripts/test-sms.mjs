#!/usr/bin/env node
// scripts/test-sms.mjs — تست مستقل اتصال به وب‌سرویس ملی پیامک
//
// این اسکریپت هیچ وابستگی‌ای ندارد و مستقل از سایت اجرا می‌شود. آن را روی
// سروری اجرا کنید که به api.payamak-panel.com / rest.payamak-panel.com
// دسترسی شبکه دارد (نمونه: سرور واقعی سایت).
//
// فرمان‌ها:
//   node scripts/test-sms.mjs credit                 # اعتبار باقی‌ماندهٔ پنل
//   node scripts/test-sms.mjs send 09123456789       # ارسال آزمایشی با متن ثابت برند
//   node scripts/test-sms.mjs contact 09123456799 12345 "نام"   # دفترچه تلفن
//   node scripts/test-sms.mjs groups "نام گروه"      # ساخت گروه در دفترچه تلفن
//
// تنظیمات از فایل .env پروژه (یا متغیرهای محیطی) خوانده می‌شود:
//   MELLI_USERNAME، MELLI_PASSWORD، MELLI_FROM،

import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const REST_ENVOI = "https://rest.payamak-panel.com/api/SendSMS";
const SOAP_ENVOI = "http://api.payamak-panel.com/post/Send.asmx";
const SOAP_CONTACTS = "http://api.payamak-panel.com/post/Contacts.asmx";

/* ---------------------------------- .env ---------------------------------- */

function chargerEnv() {
  try {
    const lignes = fs.readFileSync(path.join(process.cwd(), ".env"), "utf8").split(/\r?\n/);
    for (const ligne of lignes) {
      const m = /^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)\s*$/.exec(ligne);
      if (!m) continue;
      let v = m[2].trim();
      if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) v = v.slice(1, -1);
      if (!(m[1] in process.env)) process.env[m[1]] = v;
    }
  } catch {
    /* بدون .env ادامه می‌دهیم — متغیرهای محیطی کافی‌اند. */
  }
}
chargerEnv();

const USERNAME = (process.env.MELLI_USERNAME || "").trim();
const PASSWORD = (process.env.MELLI_PASSWORD || "").trim();
const FROM = (process.env.MELLI_FROM || "").trim();

/* ------------------------------ پیام‌های خطا ------------------------------ */

const ERREURS = {
  reseau: "ارتباط با ملی پیامک برقرار نشد — شبکه/آی‌پی سرور را بررسی کنید.",
  0: "نام کاربری یا رمز عبور وب‌سرویس صحیح نیست.",
  2: "اعتبار پنل کافی نیست.",
  3: "محدودیت ارسال روزانه.",
  5: "شمارهٔ فرستنده معتبر نیست.",
  6: "سامانه در حال به‌روزرسانی است.",
  9: "ارسال از خطوط عمومی از طریق وب‌سرویس ممکن نیست.",
  10: "کاربر وب‌سرویس فعال نیست.",
  11: "ارسال نشد.",
  12: "مدارک کاربر کامل نیست.",
  16: "شمارهٔ گیرنده یافت نشد.",
  17: "متن پیامک خالی است.",
  18: "شمارهٔ گیرنده نامعتبر است.",
  19: "از محدودیت ساعتی فراتر رفته‌اید.",
  35: "شمارهٔ گیرنده در لیست سیاه مخابرات است.",
  "-1": "دسترسی وب‌سرویس غیرفعال است.",
  "-2": "محدودیت تعداد شماره‌ها.",
  "-3": "خط ارسالی تعریف نشده است.",
  "-4": "کد الگو (bodyId) صحیح نیست یا تأیید نشده.",
  "-5": "متن با متغیرهای الگو همخوانی ندارد.",
  "-110": "الزام استفاده از ApiKey به‌جای رمز عبور.",
  "-109": "باید آی‌پی مجاز برای وب‌سرویس تنظیم شود.",
  "-111": "آی‌پی درخواست‌کننده نامعتبر است.",
};

function expliquer(valeur) {
  if (valeur && /^\d{10,}$/.test(valeur)) return `✅ ارسال موفق — شناسهٔ رکورد (recId): ${valeur}`;
  const message = ERREURS[valeur] || `کد نامشخص: ${valeur}`;
  return `❌ ${message} (کد: ${valeur})`;
}

/* ------------------------------ فراخوانی‌ها ------------------------------ */

async function restEnvoi(methode, params) {
  const rep = await fetch(`${REST_ENVOI}/${methode}`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded; charset=utf-8" },
    body: new URLSearchParams(params).toString(),
  });
  const brut = (await rep.text()).trim();
  console.log(`↩ پاسخ خام (${methode}) :`, brut);
  try {
    const j = JSON.parse(brut);
    if (j.Value !== undefined) return String(j.Value);
    if (j.value !== undefined) return String(j.value);
  } catch { /* پاسخ خام عددی است */ }
  return brut.replace(/["'\s]/g, "");
}

function enveloppe(action, params) {
  const echapper = (v) => String(v).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const corps = Object.entries(params).map(([k, v]) => `<${k}>${echapper(v)}</${k}>`).join("");
  return (
    `<?xml version="1.0" encoding="utf-8"?>` +
    `<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" ` +
    `xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">` +
    `<soap:Body><${action} xmlns="http://tempuri.org/">${corps}</${action}></soap:Body></soap:Envelope>`
  );
}

async function soap(url, action, params) {
  const rep = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "text/xml; charset=utf-8", SOAPAction: `http://tempuri.org/${action}` },
    body: enveloppe(action, params),
  });
  const texte = await rep.text();
  const m = texte.match(new RegExp(`<${action}Result>([\\s\\S]*?)</${action}Result>`));
  return m ? m[1].trim() : texte.slice(0, 300);
}

function verifierIdentifiants() {
  if (!USERNAME || !PASSWORD) {
    console.error("❌ MELLI_USERNAME یا MELLI_PASSWORD تنظیم نشده است (فایل .env یا متغیرهای محیطی).");
    process.exit(1);
  }
  console.log(`• حساب پنل: ${USERNAME}`);
}

/* --------------------------------- فرمان‌ها --------------------------------- */

async function commandeCredit() {
  verifierIdentifiants();
  const brut = await soap(SOAP_ENVOI, "GetCredit", { username: USERNAME, password: PASSWORD });
  const credit = Number(brut);
  if (Number.isFinite(credit) && brut !== "") console.log(`✅ اعتبار باقی‌ماندهٔ پنل: ${credit} تومان`);
  else console.log(`❌ دریافت اعتبار ناموفق — پاسخ: ${brut}`);
}

async function commandeSend(to) {
  verifierIdentifiants();
  if (!FROM) { console.error("❌ MELLI_FROM (شمارهٔ خط فرستنده) تنظیم نشده است."); process.exit(1); }
  // همان متن ثابتی که سایت ارسال می‌کند — دو خط، کد ۵ رقمی در انتها.
  const code = crypto.randomInt(10000, 100000).toString();
  const texte = `زیبولوژی\nکد ورود : ${code}`;
  console.log(`• ارسال پیامک آزمایشی از خط ${FROM} به ${to} — متن:\n${texte}\n`);
  const valeur = await restEnvoi("SendSMS", { username: USERNAME, password: PASSWORD, to, from: FROM, text: texte });
  console.log(expliquer(valeur));
}

/* وب‌سرویس خدماتی الگو (پترن) — مسیر توصیه‌شده برای کد تأیید:
   ارسال از خط خدماتی اشتراکی؛ عبور از بلک‌لیست و محدودیت ۸صبح-۱۰شبِ
   خطوط تبلیغاتی. MELLI_PATTERN_ID = کد الگوی تأییدشدهٔ پنل. */
async function commandePattern(to) {
  verifierIdentifiants();
  const PATTERN = (process.env.MELLI_PATTERN_ID || "").trim();
  if (!PATTERN) {
    console.error("❌ MELLI_PATTERN_ID تنظیم نشده است — کد الگوی «کد تأیید» تأییدشده را از پنل (ابزار ویژه ← وب‌سرویس خدماتی) بردارید و در .env بگذارید.");
    process.exit(1);
  }
  if (!to) { console.error("❌ شمارهٔ موبایل را مشخص کنید: pattern 09123456789"); process.exit(1); }
  const code = crypto.randomInt(10000, 100000).toString();
  console.log(`• ارسال کد آزمایشی ${code} با الگو ${PATTERN} به ${to} — از خط خدماتی اشتراکی (BaseServiceNumber) …`);
  const valeur = await restEnvoi("BaseServiceNumber", { username: USERNAME, password: PASSWORD, to, bodyId: PATTERN, text: code });
  console.log(expliquer(valeur));
}

async function commandeContact(to, groupId, nom) {
  verifierIdentifiants();
  if (!groupId) { console.error("❌ شناسهٔ گروه دفترچه تلفن را مشخص کنید: contact 09123456799 <groupId> \"نام\""); process.exit(1); }
  console.log(`• بررسی موجود بودن ${to} در دفترچه تلفن …`);
  const existe = await soap(SOAP_CONTACTS, "CheckMobileExistInContact", { username: USERNAME, password: PASSWORD, mobileNumber: to });
  if (existe === "1") { console.log("ℹ این شماره از قبل در دفترچه تلفن موجود است — کاری انجام نشد."); return; }
  console.log(`• افزودن ${to} به گروه ${groupId}${nom ? ` با نام «${nom}»` : ""} …`);
  const brut = await soap(SOAP_CONTACTS, "AddContact", {
    username: USERNAME, password: PASSWORD, groupIds: groupId,
    firstname: nom || "", lastname: "", nickname: "", corporation: "",
    mobilenumber: to, phone: "", fax: "", birthdate: "0001-01-01T00:00:00",
    email: "", gender: "0", province: "0", city: "0", address: "", postalCode: "",
    additionaldate: "0001-01-01T00:00:00", additionaltext: "",
    descriptions: "زیبولوژی — تست اسکریپت",
  });
  if (brut === "1") console.log("✅ مخاطب در دفترچه تلفن ثبت شد.");
  else console.log(`❌ ثبت مخاطب ناموفق — پاسخ: ${brut}`);
}

async function commandeGroups(nomGroupe) {
  verifierIdentifiants();
  if (!nomGroupe) { console.error('❌ نام گروه را مشخص کنید: groups "نام گروه"'); process.exit(1); }
  console.log(`• ساخت گروه «${nomGroupe}» در دفترچه تلفن …`);
  const brut = await soap(SOAP_CONTACTS, "AddGroup", {
    Username: USERNAME, Password: PASSWORD, GroupName: nomGroupe,
    Descriptions: "زیبولوژی", Showtochilds: "false",
  });
  if (brut === "1") console.log("✅ گروه ساخته شد — شناسهٔ آن را از پنل (گروه‌های دفترچه تلفن) بردارید.");
  else console.log(`❌ ساخت گروه ناموفق — پاسخ: ${brut}`);
}

/* ---------------------------------- اجرا ---------------------------------- */

const [cmd, ...args] = process.argv.slice(2);
try {
  if (cmd === "credit") await commandeCredit();
  else if (cmd === "send") await commandeSend(args[0]);
  else if (cmd === "pattern") await commandePattern(args[0]);
  else if (cmd === "contact") await commandeContact(args[0], args[1], args[2]);
  else if (cmd === "groups") await commandeGroups(args[0]);
  else {
    console.log("استفاده: node scripts/test-sms.mjs <credit|send|pattern|contact|groups> [آرگومان‌ها]");
    console.log("  credit                — اعتبار باقی‌ماندهٔ پنل");
    console.log("  send <موبایل>         — ارسال آزمایشی با متن ثابت برند (SendSMS از خط اختصاصی)");
    console.log("  pattern <موبایل>      — ارسال آزمایشی با وب‌سرویس الگو (خط خدماتی اشتراکی — توصیه‌شده)");
    console.log('  contact <موبایل> <groupId> ["نام"] — افزودن به دفترچه تلفن');
    console.log('  groups ["نام گروه"]   — ساخت گروه در دفترچه تلفن');
  }
} catch (e) {
  console.error("❌ خطا:", e instanceof Error ? e.message : e);
  process.exit(1);
}
