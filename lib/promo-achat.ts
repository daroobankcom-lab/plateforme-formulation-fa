// lib/promo-achat.ts — بخش تبلیغاتی «گام بعدی شما» در ایمیل/فاکتور خرید.
//
// خواست مدیر : در انتهای ایمیل/فاکتور مشتری، محصولات زیبولوژی با عکس و
// لینک معرفی شوند — «به‌صورت شانسی و اتفاقی» و «در هر خرید عوض شود، حتی
// اگر یک نفر دو بار خرید متفاوت انجام دهد».
//
// پوشش کامل سه خانوادهٔ دوره + کتاب‌ها (خواست مدیر — «چرخشی و تصادفی») :
//   · ۱ دورهٔ ویدیویی ضبط‌شده  → /video-cosmetic-formulation-courses/<urlSlug>
//     (۳۱ دوره — data/courses.json — عکس اختصاصی هر دوره)
//   · ۱ دورهٔ آنلاین          → /online-cosmetic-formulation-courses/<slug>
//     (۲۰ دوره — lib/formations-en-ligne — تصویر رسمی صفحهٔ دوره‌های آنلاین)
//   · ۱ کارگاه حضوری          → /in-person-cosmetic-formulation-workshops#themes
//     (۱۴ کارگاه — lib/ateliers — تصویر رسمی صفحهٔ کارگاه‌ها)
//   · ۲ کتاب                  → /books/<urlSlug>
//     (۵۵ کتاب — data/books.json — جلد واقعی هر کتاب)
//
// یعنی در هر ایمیل هر سه نوع دوره حتماً حضور دارند («چرخشی») و انتخابِ
// موردِ هر خانواده تصادفی است («تصادفی») — با هر خرید تازه عوض می‌شود.
//
// رویه :
// ۱) انتخاب : نمونه‌گیری Fisher–Yates از هر خانواده؛ slugهای «خرید همین
//    سفارش» + «خریدهای قبلی همان مشتری» حذف می‌شوند تا محصولِ داشته‌اش
//    تبلیغ نشود. اگر استخری خالی بود (مثلاً همهٔ دوره‌های آنلاین را خریده)
//    جای خالی از استخرهای دیگر پر می‌شود — همیشه ۳ کارت دوره + ۲ کتاب.
// ۲) تصویر : ایمیل از URL میزبانی‌شدهٔ سایت می‌گیرد؛ PDF از دیسکِ همان
//    سرور می‌خواند و data-URI جاگذاری می‌کند — بدون شبکه در لحظهٔ رندر.
// ۳) مقاومت : هر شکست این ماژول فقط لاگ می‌شود؛ ایمیل/فاکتور بدون بخش
//    تبلیغاتی می‌رود و جریان خرید سالم می‌ماند.

import fs from "node:fs";
import path from "node:path";
import { lireCours, lireLivresPublies, urlSlugCours } from "./catalog";
import type { Cours, Livre } from "./catalog";
import { titreAffichage, urlSlugLivre } from "./librairie";
import { visuelCours } from "./cours-images";
import { FORMATIONS_EN_LIGNE, type FormationEnLigne } from "./formations-en-ligne";
import { ATELIERS, type Atelier } from "./ateliers";
import { num } from "./store";

const SITE = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";

/** تعداد کارت‌های دوره در هر ایمیل (۱ ویدیویی + ۱ آنلاین + ۱ حضوری). */
export const NB_COURS_PROMO = 3;
/** تعداد کارت‌های کتاب در هر ایمیل. */
export const NB_LIVRES_PROMO = 2;

/** تصویر رسمی صفحهٔ دوره‌های آنلاین (og همان صفحه — هم در ایمیل هم در PDF). */
const IMAGE_EN_LIGNE = "/images/formations-en-ligne/dr-aria-moradkhani-og.jpg";
/** تصویر رسمی صفحهٔ کارگاه‌های حضوری. */
const IMAGE_ATELIER = "/images/trainer/dr-aria-moradkhani-og.jpg";
/** لنگر بخش «موضوع کارگاه‌ها» در صفحهٔ کارگاه‌ها. */
const LIEN_ATELIERS = `${SITE}/in-person-cosmetic-formulation-workshops#themes`;

export type TypePromo = "video" | "online" | "atelier" | "book";

const ETIQUETTE: Record<TypePromo, string> = {
  video: "دورهٔ ویدیویی ضبط‌شده",
  online: "دورهٔ آنلاین",
  atelier: "کارگاه حضوری",
  book: "کتاب",
};

export type ProduitPromo = {
  type: TypePromo;
  /** slug داخلی محصول — برای حذف از انتخاب‌های بعدی (کارگاه حضوری: شناسهٔ ساختگی، خریدنی نیست). */
  slug: string;
  titre: string;
  sousTitre: string;
  /** قیمت به تومان — کارگاه حضوری قیمت ندارد (0 = بدون نمایش قیمت). */
  prix: number;
  /** لینک صفحهٔ عمومی محصول (کامل، کلیک‌پذیر در ایمیل و PDF). */
  url: string;
  /** تصویر میزبانی‌شده برای ایمیل (خالی = کارت بدون عکس). */
  imageUrl: string;
  /** فایل تصویر روی دیسک برای PDF — با ajouterImagesPdf به data-URI تبدیل می‌شود. */
  imageFichier?: string;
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

function prendre<T>(items: T[], alea: () => number): T | undefined {
  if (!items.length) return undefined;
  return items[Math.floor(alea() * items.length)];
}

/** slug جلد کتاب از فیلد couverture (شکل «/api/covers/<slug>»). */
function slugCouverture(livre: Pick<Livre, "couverture">): string | null {
  const m = livre.couverture?.match(/\/api\/covers\/([a-z0-9-]+)$/i);
  return m ? m[1] : null;
}

/* ---------------------------- تبدیل به کارت ---------------------------- */

function versPromoVideo(c: Cours): ProduitPromo {
  const us = urlSlugCours(c);
  return {
    type: "video",
    slug: c.slug,
    titre: c.titre,
    sousTitre: c.sousTitre || c.pole || "",
    prix: c.prix,
    url: `${SITE}/video-cosmetic-formulation-courses/${us}`,
    imageUrl: `${SITE}/images/courses/${us}.jpg`,
    imageFichier: `public/images/courses/${us}.webp`,
    alt: visuelCours(us)?.alt ?? c.titre,
  };
}

function versPromoEnLigne(f: FormationEnLigne): ProduitPromo {
  return {
    type: "online",
    slug: f.slug,
    titre: f.titre,
    sousTitre: f.famille || f.sousTitre || "",
    prix: f.prix,
    url: `${SITE}/online-cosmetic-formulation-courses/${f.slug}`,
    imageUrl: `${SITE}${IMAGE_EN_LIGNE}`,
    imageFichier: `public${IMAGE_EN_LIGNE}`,
    alt: `دورهٔ آنلاین ${f.titre}`,
  };
}

function versPromoAtelier(a: Atelier, i: number): ProduitPromo {
  return {
    type: "atelier",
    slug: `atelier-${i}`,
    titre: a.titre,
    sousTitre: a.objectif || "",
    prix: 0,
    url: LIEN_ATELIERS,
    imageUrl: `${SITE}${IMAGE_ATELIER}`,
    imageFichier: `public${IMAGE_ATELIER}`,
    alt: `کارگاه حضوری ${a.titre}`,
  };
}

function versPromoLivre(l: Livre): ProduitPromo {
  const cover = slugCouverture(l);
  // کارت تبلیغاتی هم عنوان نمایشی را نشان می‌دهد تا مشتری در همهٔ نقاط
  // (فایل خرید، فاکتور، ایمیل) یک عنوان یکسان ببیند.
  const titre = titreAffichage(l);
  return {
    type: "book",
    slug: l.slug,
    titre,
    sousTitre: l.sousTitre || "",
    prix: l.prix ?? 0,
    url: `${SITE}/books/${urlSlugLivre(l)}`,
    imageUrl: cover ? `${SITE}/api/covers/${cover}` : "",
    alt: `جلد کتاب ${titre}`,
  };
}

/* ------------------------------- استخرها ------------------------------- */

/** سه استخر دوره + استخر کتاب — فقط محصولات واقعی و منتشرشدهٔ سایت. */
function construirePools(exclure: ReadonlySet<string>) {
  const video = lireCours()
    .filter((c) => !exclure.has(c.slug))
    .map(versPromoVideo);
  const online = FORMATIONS_EN_LIGNE.filter((f) => !exclure.has(f.slug)).map(versPromoEnLigne);
  const atelier = ATELIERS.map(versPromoAtelier);
  const livres = lireLivresPublies()
    .filter((l) => !exclure.has(l.slug))
    .map(versPromoLivre);
  return { video, online, atelier, livres };
}

/**
 * انتخاب تصادفی پیشنهادهای این خرید — «چرخشی و تصادفی» :
 * همیشه ۱ دورهٔ ویدیویی + ۱ دورهٔ آنلاین + ۱ کارگاه حضوری + ۲ کتاب؛
 * موردِ هر خانواده تصادفی، پس با هر خرید تازه عوض می‌شود.
 * `exclure`: slugهای خرید همین سفارش و خریدهای قبلی مشتری.
 */
export function choisirPromo(exclure: ReadonlySet<string>, alea: () => number = Math.random): PromoAchat {
  const { video, online, atelier, livres } = construirePools(exclure);

  // یک نمونهٔ تصادفی از هر خانواده — چرخش بین سه نوع دوره.
  const cours: ProduitPromo[] = [];
  const deja = new Set<string>();
  for (const pool of [video, online, atelier]) {
    const p = prendre(pool, alea);
    if (p && !deja.has(p.slug)) {
      cours.push(p);
      deja.add(p.slug);
    }
  }
  // جای خالی (استخری خالی/تمام‌شده) از بقیهٔ دوره‌ها پر می‌شود.
  const reste = [...video, ...online, ...atelier].filter((p) => !deja.has(p.slug));
  for (const p of melanger(reste, alea)) {
    if (cours.length >= NB_COURS_PROMO) break;
    cours.push(p);
    deja.add(p.slug);
  }

  // ترتیب کارت‌های دوره هم تصادفی — ترتیب خانواده‌ها ثابت نمی‌ماند.
  const coursMeles = melanger(cours, alea);

  const choisisLivres: ProduitPromo[] = [];
  const dejaLivres = new Set<string>();
  for (const p of melanger(livres, alea)) {
    if (choisisLivres.length >= NB_LIVRES_PROMO) break;
    if (!dejaLivres.has(p.slug)) {
      choisisLivres.push(p);
      dejaLivres.add(p.slug);
    }
  }

  return { cours: coursMeles.slice(0, NB_COURS_PROMO), livres: choisisLivres };
}

/* ------------------------------- تصاویر PDF ------------------------------- */

function mimeDepuisExt(ext: string): string {
  if (ext === ".png") return "image/png";
  if (ext === ".webp") return "image/webp";
  if (ext === ".svg") return "image/svg+xml";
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
  const premier = fs.readdirSync(dir).find((f) => /\.(jpe?g|png|webp)$/i.test(f));
  return premier ? path.join(dir, premier) : null;
}

function lireDataUri(fichier: string): string | undefined {
  try {
    const b64 = fs.readFileSync(fichier).toString("base64");
    const mime = mimeDepuisExt(path.extname(fichier).toLowerCase());
    return `data:${mime};base64,${b64}`;
  } catch {
    return undefined;
  }
}

/** پرکردن imagePdf برای رندر PDF (از دیسک — ایمیل URL میزبانی‌شده دارد). */
export function ajouterImagesPdf(promo: PromoAchat): PromoAchat {
  const remplir = (p: ProduitPromo): ProduitPromo => {
    if (p.imageFichier && fs.existsSync(p.imageFichier)) {
      const uri = lireDataUri(p.imageFichier);
      if (uri) return { ...p, imagePdf: uri };
    }
    // جایگزین‌ها : دورهٔ ویدیویی .jpg کنار .webp — کتاب از مسیر /api/covers.
    if (p.type === "video") {
      const jpg = (p.imageFichier ?? "").replace(/\.webp$/, ".jpg");
      const uri = jpg ? lireDataUri(jpg) : undefined;
      return uri ? { ...p, imagePdf: uri } : p;
    }
    if (p.type === "book") {
      const cover = p.imageUrl.match(/\/api\/covers\/([a-z0-9-]+)$/i)?.[1];
      const f = cover ? cheminCouverture(cover) : null;
      const uri = f ? lireDataUri(f) : undefined;
      return uri ? { ...p, imagePdf: uri } : p;
    }
    return p;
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

/** خط توضیح هر کارت : قیمت (اگر دارد) + نوع محصول. */
function ligneEtiquette(p: ProduitPromo): string {
  return p.prix > 0 ? `${prixFa(p.prix)} · ${ETIQUETTE[p.type]}` : ETIQUETTE[p.type];
}

/** نسخهٔ متنی ایمیل — بعد از متن فاکتور. */
export function lignesPromoTexte(promo: PromoAchat): string {
  const tous = [...promo.cours, ...promo.livres];
  if (!tous.length) return "";
  return (
    "\n\n─────────\nگام بعدی شما — دوره‌ها و کتاب‌های زیبولوژی (پیشنهاد امروز):\n" +
    tous.map((p) => `• ${p.titre} — ${ligneEtiquette(p)}\n  ${p.url}`).join("\n")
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
             <a href="${p.url}"><img src="${p.imageUrl}" width="96" ${p.type === "video" ? 'height="64"' : 'height="96"'} alt="${p.alt}" style="display:block;margin:0 auto;border-radius:8px;border:1px solid #e2e8e5"></a>
           </td>`
        : "";
      return `<tr>${img}
        <td style="padding:10px 12px 10px 4px;vertical-align:middle">
          <a href="${p.url}" style="font-size:14px;font-weight:700;color:#1d5b50;text-decoration:none">${p.titre}</a>
          <div style="font-size:11.5px;color:#6b7a75;line-height:1.8">${p.sousTitre ? couper(p.sousTitre, 90) : ""}</div>
          <div style="font-size:12.5px;color:#7a5a1e;font-weight:700;margin-top:3px">${ligneEtiquette(p)}</div>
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
        <span class="cp-type">${ETIQUETTE[p.type]}</span>
        <span class="cp-prix">${ligneEtiquette(p)}</span>
      </span>
    </a>`,
    )
    .join("");

  return `
  <h2>گام بعدی شما — دوره‌ها و کتاب‌های زیبولوژی</h2>
  <p class="intro-promo">این پیشنهادها امروز برای شما انتخاب شده‌اند؛ با هر خرید تازه عوض می‌شوند.</p>
  <div class="grille-promo">${cartes}</div>`;
}
