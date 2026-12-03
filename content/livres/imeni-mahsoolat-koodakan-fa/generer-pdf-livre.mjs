#!/usr/bin/env node
// Génération PDF fidèle (A4, RTL, Vazirmatn, signets TOC) pour ce volume uniquement.
// Ne touche pas à data/books.json (intégration Master uniquement).

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer";
import chromium from "@sparticuz/chromium";
import { execSync } from "node:child_process";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, "..", "..", "..");
const slug = "imeni-mahsoolat-koodakan-fa";
const htmlPath = path.join(__dirname, "livre.html");
const outputDir = path.join(ROOT, "content", "books", slug);
const pdfPath = path.join(outputDir, `${slug}.pdf`);

// Extraire les bibliothèques NSS (al2023.tar.br) si absentes
if (!fs.existsSync("/tmp/alibs/lib/libnss3.so")) {
  execSync(
    `python3 -c "import brotli,tarfile,io,os;os.makedirs('/tmp/alibs',exist_ok=True);` +
      `tarfile.open(fileobj=io.BytesIO(brotli.decompress(open('${path.join(ROOT, "node_modules/@sparticuz/chromium/bin/al2023.tar.br")}','rb').read()))).extractall('/tmp/alibs')"`,
    { stdio: "inherit" }
  );
}

function loadFontFace(weight) {
  const fontPath = path.join(
    ROOT, "node_modules", "@fontsource", "vazirmatn", "files",
    `vazirmatn-arabic-${weight}-normal.woff2`
  );
  if (!fs.existsSync(fontPath)) return "";
  const font = fs.readFileSync(fontPath).toString("base64");
  return `@font-face { font-family: "Vazirmatn"; font-style: normal; font-weight: ${weight}; font-display: block; src: url(data:font/woff2;base64,${font}) format("woff2"); }`;
}
const PERSIAN_FONT_CSS = [400, 700].map(loadFontFace).filter(Boolean).join("\n");

const footerRule = `content: "صفحه " counter(page) " از " counter(pages); font-family: Vazirmatn, Tahoma, sans-serif;`;

fs.mkdirSync(outputDir, { recursive: true });

const browser = await puppeteer.launch({
  headless: "new",
  executablePath: await chromium.executablePath(),
  args: [...chromium.args, "--no-sandbox", "--disable-setuid-sandbox"],
  env: { ...process.env, LD_LIBRARY_PATH: "/tmp/alibs/lib" },
});
const page = await browser.newPage();
try {
  await page.goto("file://" + htmlPath, { waitUntil: "networkidle0", timeout: 60000 });

  const pageInfo = await page.evaluate(async () => {
    await document.fonts.ready;
    const imgs = Array.from(document.images);
    await Promise.all(
      imgs.map((img) =>
        img.complete
          ? Promise.resolve()
          : new Promise((resolve) => { img.onload = img.onerror = resolve; })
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
      ${PERSIAN_FONT_CSS}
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

  console.log("OK", pdfPath, "toc entries:", pageInfo.tocTitles.length);
} catch (e) {
  console.error("ERREUR", e.message);
  process.exitCode = 1;
} finally {
  await page.close();
  await browser.close();
}
