// lib/facture-pdf.ts — فاکتور خرید مشتری به‌صورت PDF (RTL فارسی، خودکفا).
//
// خواست مدیر : ایمیلی که پس از خرید موفق برای مشتری می‌رود باید «حتما یک
// PDF کامل» باشد — شامل جزئیات دقیق خرید (اقلام/تعداد/قیمت/جمع)، شمارهٔ
// سفارش، تاریخ، و لینک‌های دسترسی (محیط کاربری + خود سایت).
//
// رویه : همان الگوی اثبات‌شدهٔ PDF دانشنامۀ سایت (scripts/generer-pdf-encyclopedie.mjs)
// اما داخل خودِ اپ — HTML با فونتِ جاگذاری‌شدهٔ وزیرمتن (base64 از
// public/fonts — همیشه در ایمیج موجود است) که با مرورگر headless
// (puppeteer / کروم ایمیج) به A4 چاپ می‌شود. هیچ وابستگی بیرونی و هیچ
// سرویس خارجی — و هیچ دادهٔ جعلی: همهٔ اقلام از خودِ سفارش می‌آیند.
//
// مقاومت : شکست تولید PDF هرگز جریان خرید/ایمیل را نمی‌شکند (فراخواننده
// آن را try/catch می‌گیرد و ایمیل بدون پیوست می‌رود). هم‌زمانی: تولیدها
// با زنجیرهٔ promise سریال می‌شوند تا همیشه فقط یک مرورگر در حافظه باشد.

import fs from "node:fs";
import path from "node:path";
import type { Order } from "./orders";
import { num } from "./store";

const SITE = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";
const LIEN_ESPACE = `${SITE}/account`;

/* --------------------------------- فونت --------------------------------- */

/** woff2 وزیرمتن از public/fonts — پوشهٔ public مستقیم داخل ایمیج کپی می‌شود. */
function fontB64(poids: 400 | 800): string {
  const p = path.join(process.cwd(), "public", "fonts", `vazirmatn-${poids}.woff2`);
  return fs.readFileSync(p).toString("base64");
}

/* --------------------------------- ابزار --------------------------------- */

function echapper(t: string): string {
  return t
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function toman(n: number): string {
  return `${num(n)} تومان`;
}

function quandFa(iso?: string): string {
  if (!iso) return "—";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "full", timeStyle: "short" }).format(d);
}

function typeProduitFa(t: string): string {
  if (t === "book") return "کتاب";
  if (t === "course") return "دورهٔ ویدیویی";
  if (t === "formation") return "دورهٔ آنلاین";
  return t;
}

/* ------------------------------- قالب HTML ------------------------------- */

/**
 * قالب HTML فاکتور — exported برای عیب‌یابی/تست (بدون مرورگر).
 * `promoHtml` : بخش «گام بعدی شما» (blocPromoPdf) در انتهای فاکتور.
 */
export function htmlFacture(o: Order, promoHtml?: string): string {
  const f400 = fontB64(400);
  const f800 = fontB64(800);

  const meta = `
    <tr>
      <th>شمارهٔ سفارش</th><td dir="ltr" class="mono">${echapper(o.ref)}</td>
      <th>تاریخ و ساعت پرداخت</th><td>${quandFa(o.paidAt || o.createdAt)}</td>
    </tr>
    <tr>
      <th>مشتری</th><td>${estTelephone(o.email) ? "عضویت با شمارهٔ موبایل" : `<span dir="ltr">${echapper(o.email)}</span>`}</td>
      <th>شناسهٔ پرداخت</th><td dir="ltr" class="mono">${echapper(o.paymentRef || o.paymentProvider || "—")}</td>
    </tr>`;

  const lignes = o.lines
    .map(
      (l, i) => `
    <tr>
      <td class="c">${num(i + 1)}</td>
      <td><b>${echapper(l.titre)}</b>${l.sousTitre ? `<span class="sous">${echapper(l.sousTitre)}</span>` : ""}</td>
      <td class="c">${typeProduitFa(l.type)}</td>
      <td class="c">${num(l.quantity)}</td>
      <td class="c">${l.prix > 0 ? toman(l.prix) : "—"}</td>
      <td class="c"><b>${l.prix > 0 ? toman(l.prix * l.quantity) : "—"}</b></td>
    </tr>`,
    )
    .join("");

  return `<!DOCTYPE html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<style>
  @font-face { font-family:"Vazirmatn"; font-style:normal; font-weight:400; src:url(data:font/woff2;base64,${f400}) format("woff2"); }
  @font-face { font-family:"Vazirmatn"; font-style:normal; font-weight:800; src:url(data:font/woff2;base64,${f800}) format("woff2"); }
  @page { size: A4; margin: 0; }
  * { box-sizing: border-box; }
  body { font-family:"Vazirmatn", Tahoma, sans-serif; color:#101f1b; font-size:10.4pt; line-height:2; background:#fdfcf9; margin:0; }
  .bandeau { background:#2c6e63; color:#fdfcf9; padding:22px 28px; display:flex; justify-content:space-between; align-items:center; }
  .marque { font-size:20pt; font-weight:800; letter-spacing:.5px; }
  .marque small { display:block; font-size:8.5pt; font-weight:400; color:#e8d7b5; letter-spacing:1px; }
  .doc { text-align:left; font-size:10.5pt; }
  .doc b { font-size:13pt; display:block; }
  .feuille { padding:20px 28px 26px; }
  h2 { font-size:12pt; margin:14px 0 8px; color:#2c6e63; border-bottom:1.5px solid #2c6e63; padding-bottom:4px; }
  table { width:100%; border-collapse:collapse; font-size:9.6pt; margin:8px 0 6px; }
  th { background:#eef3f1; font-weight:800; padding:7px 9px; border:1px solid #d8dedb; text-align:right; white-space:nowrap; }
  td { padding:7px 9px; border:1px solid #d8dedb; vertical-align:top; }
  .c { text-align:center; white-space:nowrap; }
  .mono { font-variant-numeric: tabular-nums; }
  .sous { display:block; font-size:8.4pt; color:#6b7a75; font-weight:400; }
  .total td { background:#f5efe2; border:1.4px solid #c99a4b; font-size:11pt; font-weight:800; text-align:center; color:#7a5a1e; }
  .acces { margin:16px 0 0; padding:14px 16px; border:1.6px solid #2c6e63; border-radius:10px; background:#eef3f1; }
  .acces b { display:block; margin-bottom:4px; }
  .lien { color:#1d5b50; font-weight:800; text-decoration:none; border-bottom:1.5px solid #c99a4b; font-variant-numeric:tabular-nums; }
  .pied { margin-top:22px; border-top:1px solid #d8dedb; padding-top:10px; font-size:8.4pt; color:#6b7a75; display:flex; justify-content:space-between; }
  .grain { text-align:center; color:#8a7a55; font-size:9pt; margin-top:10px; }
  .intro-promo { font-size:8.8pt; color:#6b7a75; margin:0 0 8px; }
  .grille-promo { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
  .carte-promo { display:flex; align-items:center; gap:10px; border:1px solid #d8dedb; border-radius:9px;
    padding:9px; text-decoration:none; color:#101f1b; background:#ffffff; }
  .carte-promo img { height:58px; width:auto; max-width:86px; border-radius:5px; border:1px solid #e2e8e5; object-fit:cover; }
  .cp-txt b { display:block; font-size:9.6pt; line-height:1.75; }
  .cp-type { display:block; font-size:7.8pt; color:#6b7a75; }
  .cp-prix { display:block; font-size:9pt; font-weight:800; color:#7a5a1e; margin-top:2px; font-variant-numeric:tabular-nums; }
</style></head>
<body>
  <div class="bandeau">
    <div class="marque">زیبولوژی<small>آموزش فرمولاسیون آرایشی و بهداشتی</small></div>
    <div class="doc"><b>فاکتور فروش</b>صادرشده الکترونیکی — zibology.ir</div>
  </div>
  <div class="feuille">
    <h2>اطلاعات سفارش</h2>
    <table>${meta}</table>

    <h2>اقلام خریداری‌شده</h2>
    <table>
      <tr><th>ردیف</th><th>عنوان</th><th>نوع</th><th>تعداد</th><th>قیمت واحد</th><th>مبلغ</th></tr>
      ${lignes}
      <tr class="total"><td colspan="5">جمع کل پرداخت‌شده</td><td>${toman(o.total)}</td></tr>
    </table>

    <div class="acces">
      <b>🔑 دسترسی به محصولات خریداری‌شده</b>
      محصولات این سفارش همیشه در حساب کاربری شما در دسترس‌اند:
      <a class="lien" dir="ltr" href="${LIEN_ESPACE}">${LIEN_ESPACE}</a>
      <br>وب‌سایت زیبولوژی: <a class="lien" dir="ltr" href="${SITE}">${SITE}</a>
      <br>پشتیبانی: از طریق صفحهٔ <a class="lien" href="${SITE}/contact">تماس با ما</a>
    </div>

    ${promoHtml ?? ""}

    <div class="pied">
      <span>از اعتماد شما به زیبولوژی سپاسگزاریم.</span>
      <span dir="ltr">${echapper(o.ref)}</span>
    </div>
    <div class="grain">— این فاکتور به‌صورت الکترونیکی صادر شده و نیازی به مهر و امضا ندارد —</div>
  </div>
</body></html>`;
}

/** حساب پیامکی (ایمیل داخلی @otp.local) — در فاکتور شمارهٔ موبایل نمایش نمی‌یابد. */
function estTelephone(email: string): boolean {
  return email.trim().toLowerCase().endsWith("@otp.local");
}

/* ------------------------------ تولید PDF ------------------------------ */

/** زنجیرهٔ سریال‌سازی — همیشه حداکثر یک مرورگر فعال در هر فرایند. */
let file: Promise<unknown> = Promise.resolve();

/**
 * تولید PDF فاکتور سفارش — Buffer آمادهٔ پیوست ایمیل.
 * خطا (نبود کروم و…) به فراخواننده برمی‌گردد تا خودش تصمیم بگیرد
 * (ایمیل بدون پیوست بفرستد) — جریان خرید هرگز شکسته نمی‌شود.
 */
export async function genererFacturePdf(order: Order, promoHtml?: string): Promise<Buffer> {
  const html = htmlFacture(order, promoHtml);
  const execution: Promise<Uint8Array> = file.then(async (): Promise<Uint8Array> => {
    const puppeteer = (await import("puppeteer")).default;
    const browser = await puppeteer.launch({
      executablePath: process.env.CHROME_EXECUTABLE_PATH || undefined,
      headless: "shell",
      args: ["--no-sandbox", "--disable-dev-shm-usage", "--font-render-hinting=none"],
    });
    try {
      const page = await browser.newPage();
      await page.setContent(html, { waitUntil: "load" });
      return await page.pdf({ format: "A4", printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
    } finally {
      try {
        await browser.close();
      } catch {
        /* بهترین‌حال ممکن */
      }
    }
  });
  // با خطا زنجیره را نشکن — فقط همین فراخوانی شکست بخورد.
  file = execution.catch(() => undefined);
  const pdf: Uint8Array = await execution;
  return Buffer.from(pdf.buffer as ArrayBuffer, pdf.byteOffset, pdf.byteLength);
}
