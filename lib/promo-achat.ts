// lib/promo-achat.ts — بخش تبلیغاتی «گام بعدی شما» در ایمیل/فاکتور خرید.
//
// خواست مدیر : در انتهای ایمیل‌های مشتری، دوره‌ها و کتاب‌های زیبولوژی با
// عکس و لینک معرفی شوند — «به‌صورت شانسی و اتفاقی»، مثلا ۳ دوره و ۲ کتاب،
// و «در هر خرید این عوض شود، حتی اگر یک نفر دو بار خرید متفاوت انجام دهد».
//
// رویه :
// ۱) انتخاب : از کاتالگ زندهٔ سایت (data/courses.json + data/books.json،
//    فقط منتشرشده‌ها) نمونهٔ تصادفی برداشته می‌شود — ۳ دوره + ۲ کتاب.
//    slugهای «خرید همین سفارش» + «خریدهای قبلی همان مشتری» حذف می‌شوند
//    تا هرگز چیزی که مشتری دارد به او تبلیغ نشود؛ به همین دلیل پیشنهادِ
//    خرید دومِ یک نفر همیشه با خرید اولش فرق می‌کند.
// ۲) تصویر : ایمیل از URL میزبانی‌شدهٔ سایت (/images/courses/*.jpg و
//    /api/covers/*) می‌گیرد؛ PDF تصویر را از دیسکِ همان سرور می‌خواند و
//    data-URI جاگذاری می‌کند — بدون هیچ درخواست شبکه در لحظهٔ رندر.
// ۳) مقاومت : هر شکست این ماژول فقط لاگ می‌شود؛ ایمیل/فاکتور بدون بخش
//    تبلیغاتی ارسال می‌شود و جریان خرید سالم می‌ماند (در فراخواننده
//    try/catch است).

import fs from "node:fs";
import path from "node:path";
import { lireCours, lireLivresPublies, urlSlugCours } from "./catalog";
import type { Cours, Livre } from "./catalog";
import { urlSlugLivre } from "./librairie";
import { visuelCours } from "./cours-images";
import { num } from "./store";

const SITE = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";

/** تعداد پیشنهادها — با هر خرید تازه انتخاب می‌شوند (قابل تنظیم). */
export const NB_COURS_PROMO = 3;
export const NB_LIVRES_PROMO = 2;

export type ProduitPromo = {
  type: "course" | "book";
  /** slug داخلی محصول (برای حذف از انتخاب‌های بعدی). */
  slug: string;
  titre: string;
  sousTitre: string;
  /** قیمت به تومان — نمایش تبلیغاتی، نه فاکتور. */
  prix: number;
  /** لینک صفحهٔ عمومی محصول (کامل، کلیک‌پذیر در ایمیل و PDF). */
  url: string;
  /** تصویر میزبانی‌شده برای ایمیل (jpg — سازگار با همهٔ کلاینت‌های ایمیل). */
  imageUrl: string;
  /** تصویر data-URI برای PDF — از دیسک خوانده می‌شود، بدون شبکه. */
  imagePdf?: string;
  alt: string;
};

export type PromoAchat = { cours: ProduitPromo[]; livres: ProduitPromo[] };

/* ------------------------------- انتخاب ------------------------------- */

/** Fisher–Yates — نمونه‌گیری یکنواخت تصادفی (alea تزریق‌شده برای تست). */
function melanger<T>(items: T[], alea: () => number): T[] {
  const t = [...items];
  for (let i = t.length - 1; i > 0; i--) {
    const j = Math.floor(alea() * (i + 1));
    [t[i], t[j]] = [t[j], t[i]];
  }
  return t;
}

/** slug جلد کتاب از فیلد couverture (شکل «/api/covers/<slug>»). */
function slugCouverture(livre: Pick<Livre, "couverture">): string | null {
  const m = livre.couverture?.match(/\/api\/covers\/([a-z0-9-]+)$/i);
  return m ? m[1] : null;
}

function versPromoCours(c: Cours): ProduitPromo {
  const us = urlSlugCours(c);
  return {
    type: "course",
    slug: c.slug,
    titre: c.titre,
    sousTitre: c.sousTitre || c.pole || "",
    prix: c.prix,
    url: `${SITE}/video-cosmetic-formulation-courses/${us}`,
    imageUrl: `${SITE}/images/courses/${us}.jpg`,
    alt: visuelCours(us)?.alt ?? c.titre,
  };
}

function versPromoLivre(l: Livre): ProduitPromo {
  const cover = slugCouverture(l);
  return {
    type: "book",
    slug: l.slug,
    titre: l.titre,
    sousTitre: l.sousTitre || "",
    prix: l.prix,
    url: `${SITE}/books/${urlSlugLivre(l)}`,
    imageUrl: cover ? `${SITE}/api/covers/${cover}` : "",
    alt: `جلد کتاب ${l.titre}`,
  };
}

/**
 * انتخاب تصادفی پیشنهادهای این خرید — ۳ دوره + ۲ کتاب.
 * `exclure`: slugهای خرید همین سفارش و خریدهای قبلی مشتری.
 */
export function choisirPromo(exclure: ReadonlySet<string>, alea: () => number = Math.random): PromoAchat {
  const cours = lireCours().filter((c) => !exclure.has(c.slug));
  const livres = lireLivresPublies().filter((l) => !exclure.has(l.slug));
  return {
    cours: melanger(cours, alea).slice(0, NB_COURS_PROMO).map(versPromoCours),
    livres: melanger(livres, alea).slice(0, NB_LIVRES_PROMO).map(versPromoLivre),
  };
}

/* ------------------------------- تصاویر PDF ------------------------------- */

function mimeDepuisExt(ext: string): string {
  if (ext === ".png") return "image/png";
  if (ext === ".webp") return "image/webp";
  return "image/jpeg";
}

/** همان منطق یافتن فایل جلد که /api/covers اجرا می‌کند — بدون شبکه. */
function cheminCouverture(coverSlug: string): string | null {
  const dir = path.join(process.cwd(), "content", "livres", coverSlug, "images", "couverture");
  if (!fs.existsSync(dir)) return null;
  const candidats = [`couverture-${coverSlug}.jpg`, `couverture-${coverSlug}.png`, `couverture-${coverSlug}.webp`];
  for (const nom of candidats) {
    const p = path.join(dir, nom);
    if (fs.existsSync(p)) return p;
  }
  for (const nom of ["couverture.jpg", "couverture.png", "couverture.webp"]) {
    const p = path.join(dir, nom);
    if (fs.existsSync(p)) return p;
  }
  const premier = fs
    .readdirSync(dir)
    .find((f) => /\.(jpe?g|png|webp)$/i.test(f));
  return premier ? path.join(dir, premier) : null;
}

function lireDataUri(fichier: string): string {
  const b64 = fs.readFileSync(fichier).toString("base64");
  const mime = mimeDepuisExt(path.extname(fichier).toLowerCase());
  return `data:${mime};base64,${b64}`;
}

/** پرکردن imagePdf برای رندر PDF (از دیسک — ایمیل URL میزبانی‌شده دارد). */
export function ajouterImagesPdf(promo: PromoAchat): PromoAchat {
  const remplir = (p: ProduitPromo): ProduitPromo => {
    if (p.type === "course") {
      const us = p.url.endsWith("/") ? p.url.slice(0, -1) : p.url;
      const webp = path.join(process.cwd(), "public", "images", "courses", path.basename(us) + ".webp");
      const jpg = webp.replace(/\.webp$/, ".jpg");
      const f = fs.existsSync(webp) ? webp : fs.existsSync(jpg) ? jpg : null;
      return f ? { ...p, imagePdf: lireDataUri(f) } : p;
    }
    const cover = p.imageUrl.match(/\/api\/covers\/([a-z0-9-]+)$/i)?.[1];
    const f = cover ? cheminCouverture(cover) : null;
    return f ? { ...p, imagePdf: lireDataUri(f) } : p;
  };
  return { cours: promo.cours.map(remplir), livres: promo.livres.map(remplir) };
}

/* ------------------------------- رندرها ------------------------------- */

function couper(t: string, max: number): string {
  return t.length > max ? `${t.slice(0, max - 1)}…` : t;
}

function prixFa(n: number): string {
  return `${num(n)} تومان`;
}

/** نسخهٔ متنی ایمیل — بعد از متن فاکتور. */
export function lignesPromoTexte(promo: PromoAchat): string {
  const tous = [...promo.cours, ...promo.livres];
  if (!tous.length) return "";
  return (
    "\n\n─────────\nگام بعدی شما — دوره‌ها و کتاب‌های زیبولوژی (پیشنهاد امروز):\n" +
    tous.map((p) => `• ${p.titre} — ${prixFa(p.prix)}\n  ${p.url}`).join("\n")
  );
}

/** بخش تبلیغاتی ایمیل — جدول ایمیل‌ساز با تصاویر میزبانی‌شده. */
export function blocPromoEmail(promo: PromoAchat): string {
  const tous = [...promo.cours, ...promo.livres];
  if (!tous.length) return "";

  const lignes = tous
    .map((p) => {
      const img = p.imageUrl
        ? `<td width="108" style="padding:10px 14px 10px 10px;vertical-align:middle;text-align:center">
             <a href="${p.url}"><img src="${p.imageUrl}" width="96" ${p.type === "course" ? 'height="64"' : 'height="96"'} alt="${p.alt}" style="display:block;margin:0 auto;border-radius:8px;border:1px solid #e2e8e5"></a>
           </td>`
        : "";
      return `<tr>${img}
        <td style="padding:10px 12px 10px 4px;vertical-align:middle">
          <a href="${p.url}" style="font-size:14px;font-weight:700;color:#1d5b50;text-decoration:none">${p.titre}</a>
          <div style="font-size:11.5px;color:#6b7a75;line-height:1.8">${p.sousTitre ? couper(p.sousTitre, 90) : ""}</div>
          <div style="font-size:12.5px;color:#7a5a1e;font-weight:700;margin-top:3px">${prixFa(p.prix)} · ${p.type === "course" ? "دورهٔ ویدیویی" : "کتاب"}</div>
        </td>
      </tr>`;
    })
    .join("");

  return `<div style="margin-top:28px;border:1.5px solid #2c6e63;border-radius:12px;overflow:hidden">
  <div style="background:#2c6e63;color:#ffffff;padding:11px 16px;font-weight:700;font-size:15px">📚 گام بعدی شما در زیبولوژی</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse;background:#f6faf8">${lignes}</table>
  <div style="padding:7px 16px 11px;font-size:11px;color:#8c867e">پیشنهادهای امروز برای شما — با هر خرید تازه عوض می‌شوند · zibology.ir</div>
</div>`;
}

/** بخش تبلیغاتی PDF — کارت‌ها با تصویر جاگذاری‌شده و لینک کلیک‌پذیر. */
export function blocPromoPdf(promo: PromoAchat): string {
  const tous = [...promo.cours, ...promo.livres];
  if (!tous.length) return "";

  const cartes = tous
    .map(
      (p) => `
    <a class="carte-promo" href="${p.url}">
      ${p.imagePdf ? `<img src="${p.imagePdf}" alt="${p.alt}">` : ""}
      <span class="cp-txt">
        <b>${p.titre}</b>
        <span class="cp-type">${p.type === "course" ? "دورهٔ ویدیویی" : "کتاب"}</span>
        <span class="cp-prix">${prixFa(p.prix)}</span>
      </span>
    </a>`,
    )
    .join("");

  return `
  <h2>گام بعدی شما — دوره‌ها و کتاب‌های زیبولوژی</h2>
  <p class="intro-promo">این پیشنهادها امروز برای شما انتخاب شده‌اند؛ با هر خرید تازه عوض می‌شوند.</p>
  <div class="grille-promo">${cartes}</div>`;
}
