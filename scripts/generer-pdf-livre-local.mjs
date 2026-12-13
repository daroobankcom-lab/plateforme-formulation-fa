#!/usr/bin/env node
// scripts/generer-pdf-livre-local.mjs — تولید PDF وفادار (A4, RTL, فونت وزیرمتن base64، تطبیق فهرست)
// مشابه scripts/generer-tous-pdf.mjs اما خروجی در پوشهٔ خودِ کتاب (content/livres/<slug>/<slug>.pdf)
// بدون دست‌زدن به data/books.json یا content/books (فریز فروشگاه).
// اجرا: CHROME_EXECUTABLE_PATH=/tmp/chromium LD_LIBRARY_PATH=/tmp/al2023/lib node scripts/generer-pdf-livre-local.mjs --slug <slug>

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..");
const LIVRES_DIR = path.join(ROOT, "content", "livres");

function loadFontFace(weight) {
  const fontPath = path.join(
    ROOT,
    "node_modules",
    "@fontsource",
    "vazirmatn",
    "files",
    `vazirmatn-arabic-${weight}-normal.woff2`
  );
  if (!fs.existsSync(fontPath)) return "";
  const font = fs.readFileSync(fontPath).toString("base64");
  return `@font-face { font-family: "Vazirmatn"; font-style: normal; font-weight: ${weight}; font-display: block; src: url(data:font/woff2;base64,${font}) format("woff2"); }`;
}

const PERSIAN_FONT_CSS = [400, 700].map(loadFontFace).filter(Boolean).join("\n");

const slugArg = process.argv.indexOf("--slug");
const slug = process.argv[slugArg + 1];
if (!slug || slug.startsWith("--")) {
  console.error("استفاده: node scripts/generer-pdf-livre-local.mjs --slug <slug>");
  process.exit(1);
}
if (slug === "grooming-mardane-fa" || slug === "shampoo-zed-shure-fa") {
  console.error("این عنوان نسخهٔ رسمیِ کنترل‌شده دارد؛ برای جلوگیری از بازنویسی مستقیم، ابتدا با content/livres/" + slug + "/build.py نامزد بسازید و پس از QA به‌طور صریح منتشر کنید.");
  process.exit(1);
}

const livreDir = path.join(LIVRES_DIR, slug);
const htmlPath = path.join(livreDir, "livre.html");
const metaPath = path.join(livreDir, "meta.json");

if (!fs.existsSync(htmlPath)) {
  console.error(`livre.html پیدا نشد: ${htmlPath}`);
  process.exit(1);
}

const meta = fs.existsSync(metaPath)
  ? JSON.parse(fs.readFileSync(metaPath, "utf8").replace(/^\uFEFF/, ""))
  : { titre: slug, auteur: "گروه آموزشی زیبولوژی", langue: "fa" };

const isRtl = (meta.langue || "fa") !== "fr";
const footerRule = isRtl
  ? `content: "صفحه " counter(page) " از " counter(pages); font-family: Vazirmatn, Tahoma, sans-serif;`
  : `content: "Page " counter(page) " / " counter(pages); font-family: Georgia, serif;`;

const pdfPath = path.join(livreDir, `${slug}.pdf`);

const browser = await puppeteer.launch({
  executablePath: process.env.CHROME_EXECUTABLE_PATH || undefined,
  headless: "new",
  args: ["--no-sandbox", "--disable-setuid-sandbox", "--allow-file-access-from-files", "--enable-local-file-accesses"],
});

const page = await browser.newPage();
try {
  await page.goto("file://" + htmlPath, { waitUntil: "networkidle0", timeout: 120000 });

  const pageInfo = await page.evaluate(async () => {
    await document.fonts.ready;
    const imgs = Array.from(document.images);
    await Promise.all(
      imgs.map((img) =>
        img.complete
          ? Promise.resolve()
          : new Promise((resolve) => {
              img.onload = img.onerror = resolve;
            })
      )
    );

    const tocLinks = Array.from(document.querySelectorAll(".toc ol li a"));
    const chapterH1s = Array.from(document.querySelectorAll("body > h1"));
    const tocTitles = [];
    tocLinks.forEach((a, idx) => {
      tocTitles.push((a.textContent || "").trim());
      if (chapterH1s[idx]) {
        const safeId = "chap-" + idx;
        a.setAttribute("href", "#" + safeId);
        chapterH1s[idx].setAttribute("id", safeId);
      }
    });

    return { tocTitles };
  });

  await page.addStyleTag({
    content: `
      ${isRtl ? PERSIAN_FONT_CSS : ""}
      @page {
        size: A4;
        margin: 22mm 20mm;
        @bottom-center {
          ${footerRule}
          font-size: 9pt;
          color: #5b6b64;
        }
      }
      @page :first {
        @bottom-center { content: none; }
      }
      @media print {
        .couverture {
          min-height: 0 !important;
          max-height: 245mm !important;
          padding-top: 6mm !important;
          page-break-inside: avoid !important;
          break-inside: avoid !important;
          page-break-after: always !important;
          break-after: page !important;
        }
        .couverture img {
          max-height: 150mm !important;
          width: auto !important;
          margin: 0 auto 14px !important;
        }
        .couverture h1, .page-titre h1, .toc h1 {
          page-break-before: auto !important;
          break-before: auto !important;
          margin-top: 16px !important;
        }
        .page-titre {
          padding-top: 70mm !important;
          page-break-inside: avoid !important;
          break-inside: avoid !important;
        }
        h1, h2, h3 {
          page-break-after: avoid !important;
          break-after: avoid !important;
        }
        img, blockquote, tr {
          page-break-inside: avoid !important;
          break-inside: avoid !important;
        }
        thead { display: table-header-group !important; }
      }
    `,
  });
  await page.evaluate(() => document.fonts.ready);

  await page.pdf({
    path: pdfPath,
    format: "A4",
    printBackground: true,
    preferCSSPageSize: true,
    displayHeaderFooter: false,
  });

  const stats = fs.statSync(pdfPath);
  console.log(`✓ PDF ساخته شد: ${pdfPath} (${(stats.size / 1024 / 1024).toFixed(2)} MB)`);
  console.log(`  فصل‌ها: ${pageInfo.tocTitles.length}`);
} catch (e) {
  console.error("✗", e.message);
  process.exitCode = 1;
} finally {
  await page.close();
  await browser.close();
}
