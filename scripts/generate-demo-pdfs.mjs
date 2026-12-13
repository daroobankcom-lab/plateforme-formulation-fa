// scripts/generate-demo-pdfs.mjs
// ساخت PDF نمایشی برای هر کتاب کاتالوگ که فایل ندارد.
// این فایل‌ها صرفاً مسیر خرید/دانلود را قابل آزمایش می‌کنند؛ فایل‌های واقعی
// را از پنل مدیریت (بخش کتاب‌ها) بارگذاری کنید.
// اجرا: node scripts/generate-demo-pdfs.mjs [--force]
// توجه: متن PDF به لاتین است (فونت‌های استاندارد PDF از فارسی پشتیبانی نمی‌کنند).

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const racine = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const fichierLivres = path.join(racine, "data", "books.json");
const racineFichiers = path.join(racine, "content", "books");

const livres = JSON.parse(fs.readFileSync(fichierLivres, "utf8"));

function echapper(t) {
  return String(t).replace(/\\/g, "\\\\").replace(/\(/g, "\\(").replace(/\)/g, "\\)");
}

function couper(texte, largeur) {
  const mots = String(texte).split(/\s+/);
  const lignes = [];
  let ligne = "";
  for (const mot of mots) {
    if (ligne.length + mot.length + 1 > largeur && ligne.length > 0) {
      lignes.push(ligne);
      ligne = mot;
    } else {
      ligne = ligne.length > 0 ? ligne + " " + mot : mot;
    }
  }
  if (ligne.length > 0) lignes.push(ligne);
  return lignes;
}

function fluxPage(blocs) {
  const morceaux = ["BT"];
  let y = 780;
  for (const b of blocs) {
    const police = b.gras ? "/F1" : "/F2";
    for (const ligne of couper(b.texte, b.largeur || 80)) {
      morceaux.push(`${police} ${b.taille} Tf 60 ${y} Td (${echapper(ligne)}) Tj`);
      y -= Math.round(b.taille * 1.45);
    }
    y -= b.espace || 10;
  }
  morceaux.push("ET");
  return morceaux.join("\n");
}

function creerPdf(pages) {
  const objets = [];
  objets.push("<< /Type /Catalog /Pages 2 0 R >>");
  const kids = pages.map((_, i) => `${5 + i * 2} 0 R`).join(" ");
  objets.push(`<< /Type /Pages /Kids [${kids}] /Count ${pages.length} >>`);
  objets.push("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>");
  objets.push("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>");
  pages.forEach((contenu, i) => {
    objets.push(
      `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.28 841.89] ` +
        `/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents ${6 + i * 2} 0 R >>`
    );
    objets.push(`<< /Length ${Buffer.byteLength(contenu, "utf8")} >>\nstream\n${contenu}\nendstream`);
  });

  let pdf = "%PDF-1.4\n";
  const positions = [];
  objets.forEach((corps, i) => {
    positions.push(Buffer.byteLength(pdf, "utf8"));
    pdf += `${i + 1} 0 obj\n${corps}\nendobj\n`;
  });
  const xrefOffset = Buffer.byteLength(pdf, "utf8");
  pdf += `xref\n0 ${objets.length + 1}\n0000000000 65535 f \n`;
  for (const pos of positions) pdf += `${String(pos).padStart(10, "0")} 00000 n \n`;
  pdf += `trailer\n<< /Size ${objets.length + 1} /Root 1 0 R >>\nstartxref\n${xrefOffset}\n%%EOF`;
  return Buffer.from(pdf, "utf8");
}

let generes = 0;
for (const livre of livres) {
  if (!livre.fichier || livre.slug === "saboon-sard-sonati-fa" || livre.slug === "shampoo-zed-shure-fa") continue;
  const dossier = path.join(racineFichiers, livre.slug);
  const cible = path.join(dossier, livre.fichier);
  if (fs.existsSync(cible) && process.argv[2] !== "--force") continue;

  const pages = [
    fluxPage([
      { texte: "COSMETIQUE PRO - DIGITAL BOOK", taille: 12, gras: true, espace: 170 },
      { texte: livre.slug, taille: 24, gras: true, espace: 18, largeur: 42 },
      { texte: "Demonstration edition - real content delivered as PDF", taille: 13, gras: false, espace: 60, largeur: 62 },
      { texte: (livre.auteur || "Cosmetique Pro").replace(/[^\x20-\x7E]/g, "-"), taille: 12, gras: true, espace: 190 },
      { texte: "This sample file proves the purchase and download pipeline.", taille: 10, gras: false, espace: 0, largeur: 70 },
    ]),
    fluxPage([
      { texte: "About this book", taille: 20, gras: true, espace: 24 },
      { texte: String(livre.resume || "").replace(/[^\x20-\x7E]/g, " ").slice(0, 500), taille: 12, gras: false, espace: 18, largeur: 78 },
      { texte: `${livre.pages} pages - format ${livre.format}`, taille: 11, gras: true, espace: 12 },
      {
        texte: "Upload the real file from the admin panel (Books section). The uploaded PDF replaces this sample automatically.",
        taille: 10,
        gras: false,
        espace: 0,
        largeur: 78,
      },
    ]),
  ];

  fs.mkdirSync(dossier, { recursive: true });
  fs.writeFileSync(cible, creerPdf(pages));
  generes += 1;
  console.log("Generated:", path.relative(racine, cible));
}

console.log(generes > 0 ? `${generes} demo PDF(s) generated.` : "Nothing to generate.");
