/**
 * Visuel de couverture des 31 formations vidéo (`/video-cosmetic-formulation-courses`).
 *
 * Un fichier photographique distinct par formation — aucune image réutilisée
 * d'une fiche à l'autre. Les fichiers vivent dans
 * `public/images/courses/<slug-public>.webp` (+ repli `.jpg`) au format 3:2,
 * 1200 × 800 px, et l'attribut ALT décrit le sujet réel de la formation (pas
 * « image de cours ») : c'est ce texte que lisent les moteurs de recherche et
 * les lecteurs d'écran.
 *
 * Photographies : banques libres (Pexels / Unsplash), recadrées puis
 * optimisées localement ; les pages sources sont listées dans
 * `public/images/courses/CREDITS.md`. Aucune marque tierce n'est identifiable
 * sur les visuels retenus.
 */

export type VisuelCours = {
  /** Chemin public du WebP (le JPEG de repli est déduit par `srcRepli`). */
  src: string;
  /** Texte alternatif persan, propre au sujet de la formation. */
  alt: string;
  /** Banque d'images d'origine, pour la traçabilité des droits. */
  credit: "Pexels" | "Unsplash";
};

const VISUELS: Record<string, VisuelCours> = {
  "pre-formulation-and-product-design": {
    src: "/images/courses/pre-formulation-and-product-design.webp",
    alt: "میز کار آزمایشگاه فرمولاسیون با بشر، ارلن و پیپت در مرحلهٔ پیش‌فرمولاسیون",
    credit: "Pexels",
  },
  "humectants-and-skin-hydration": {
    src: "/images/courses/humectants-and-skin-hydration.webp",
    alt: "نمای ماکرو از ژل شفاف با حباب‌های ریز، نشان‌دهندهٔ هومکتانت‌ها و آبرسانی پوست",
    credit: "Pexels",
  },
  "emollients-esters-and-spreadability": {
    src: "/images/courses/emollients-esters-and-spreadability.webp",
    alt: "قطرات روغن طلایی در نمای ماکرو برای نمایش امولینت‌ها و الگوی پخش‌شوندگی",
    credit: "Unsplash",
  },
  "skin-barrier-lipids": {
    src: "/images/courses/skin-barrier-lipids.webp",
    alt: "جره کرم مرطوب‌کننده در دست، نماد لیپیدهای سد اپیدرمی",
    credit: "Pexels",
  },
  "occlusives-and-plant-based-waxes": {
    src: "/images/courses/occlusives-and-plant-based-waxes.webp",
    alt: "شمع‌های موم زنبور عسل روی میز چوبی، مادهٔ انسدادی و موم گیاهی",
    credit: "Pexels",
  },
  "thickeners-gums-and-rheology": {
    src: "/images/courses/thickeners-gums-and-rheology.webp",
    alt: "قطرهٔ ژل شفاف در نوک پیپت برای نمایش غلظت‌دهنده‌ها و اصلاح رئولوژی",
    credit: "Pexels",
  },
  "proteins-and-peptides-for-skin-and-hair": {
    src: "/images/courses/proteins-and-peptides-for-skin-and-hair.webp",
    alt: "پارچهٔ ابریشم سفید با چین‌های نرم، نماد پروتئین‌ها و پپتیدهای آرایشی",
    credit: "Pexels",
  },
  "emulsion-formulation-and-texture": {
    src: "/images/courses/emulsion-formulation-and-texture.webp",
    alt: "جره کرم باز روی سطح مرمری برای نمایش امولسیون روغن در آب و بافت",
    credit: "Pexels",
  },
  "cosmetic-foams-and-foaming-systems": {
    src: "/images/courses/cosmetic-foams-and-foaming-systems.webp",
    alt: "کف صابون روی دست در روشنایی طبیعی، سامانه‌های کف‌کنندهٔ آرایشی",
    credit: "Pexels",
  },
  "silicones-in-skincare-formulation": {
    src: "/images/courses/silicones-in-skincare-formulation.webp",
    alt: "قطرات آب روی سطح آبی برای نمایش سیلیکون‌ها و حس لغزش در فرمولاسیون",
    credit: "Pexels",
  },
  "silicone-polymers-and-skin-conditioning": {
    src: "/images/courses/silicone-polymers-and-skin-conditioning.webp",
    alt: "بافت کرم ابریشمی و یکدست برای نمایش پلیمرهای سیلوکسان و کاندیشنینگ پوست",
    credit: "Pexels",
  },
  "acne-formulation-and-sebum-control": {
    src: "/images/courses/acne-formulation-and-sebum-control.webp",
    alt: "قطره‌چکان سرم روی پس‌زمینهٔ بژ، فرمولاسیون ضدآکنه و تنظیم سبوم",
    credit: "Pexels",
  },
  "retinoids-bakuchiol-and-anti-aging": {
    src: "/images/courses/retinoids-bakuchiol-and-anti-aging.webp",
    alt: "بطری کهربایی قطره‌چکان‌دار در نور گرم، رتینوئیدها و مولکول‌های ضدپیری",
    credit: "Pexels",
  },
  "aha-bha-pha-formulation": {
    src: "/images/courses/aha-bha-pha-formulation.webp",
    alt: "لوله‌های آزمایش با محلول‌های رنگی روی پایه، فرمولاسیون هیدروکسی‌اسیدها",
    credit: "Pexels",
  },
  "chemical-peels-and-exfoliation": {
    src: "/images/courses/chemical-peels-and-exfoliation.webp",
    alt: "پیلینگ صورت در محیط حرفه‌ای با ماسک و دستکش، لایه‌برداری بازسازنده",
    credit: "Pexels",
  },
  "hyperpigmentation-and-skin-brightening": {
    src: "/images/courses/hyperpigmentation-and-skin-brightening.webp",
    alt: "لیوان آب و برش‌های لیمو در نور طبیعی، محصولات روشن‌کننده و یکدست‌کنندهٔ پوست",
    credit: "Pexels",
  },
  "sensitive-skin-and-dermatitis-care": {
    src: "/images/courses/sensitive-skin-and-dermatitis-care.webp",
    alt: "زنی که کرم مراقبتی را با آرامش روی پوست می‌مالد، مراقبت از پوست واکنش‌پذیر",
    credit: "Pexels",
  },
  "skin-inflammation-and-repair": {
    src: "/images/courses/skin-inflammation-and-repair.webp",
    alt: "برگ‌های سبز با قطرات آب در نمای ماکرو، التهاب پوستی و ترمیم",
    credit: "Pexels",
  },
  "mineral-sunscreen-and-spf-formulation": {
    src: "/images/courses/mineral-sunscreen-and-spf-formulation.webp",
    alt: "نور خورشید و سایه بر شن‌های کویر، نمادی از فتوپروتکشن و فرمولاسیون ضدآفتاب معدنی",
    credit: "Unsplash",
  },
  "facial-cleansers-and-makeup-removers": {
    src: "/images/courses/facial-cleansers-and-makeup-removers.webp",
    alt: "پد پنبه‌ای و لوازم پاک‌سازی در چیدمان مینیمال، پاک‌کننده‌های پوستی",
    credit: "Pexels",
  },
  "face-masks-clays-and-active-gels": {
    src: "/images/courses/face-masks-clays-and-active-gels.webp",
    alt: "کاسهٔ خاک رس با برس و غلتک در چیدمان اسپا، ماسک‌های صورت و ژل‌های فعال",
    credit: "Pexels",
  },
  "astringents-and-balancing-toners": {
    src: "/images/courses/astringents-and-balancing-toners.webp",
    alt: "گلبرگ‌های رز در کاسهٔ شیشه‌ای، تونرها و آب گل قابض",
    credit: "Pexels",
  },
  "hair-fiber-biology-and-structure": {
    src: "/images/courses/hair-fiber-biology-and-structure.webp",
    alt: "برس مو با رشته‌های مو در دست، ساختار و فیزیولوژی فیبر مو",
    credit: "Pexels",
  },
  "shampoo-formulation-and-surfactants": {
    src: "/images/courses/shampoo-formulation-and-surfactants.webp",
    alt: "شست‌وشوی مو با شامپو زیر دوش، شیمی سورفکتانت و کف",
    credit: "Pexels",
  },
  "hair-conditioners-and-cationic-surfactants": {
    src: "/images/courses/hair-conditioners-and-cationic-surfactants.webp",
    alt: "بطری‌های شامپو و نرم‌کنندهٔ مو در چیدمان تخت، سورفکتانت‌های کاتیونی",
    credit: "Pexels",
  },
  "hair-care-performance-testing": {
    src: "/images/courses/hair-care-performance-testing.webp",
    alt: "بررسی نتیجهٔ محصول مراقبت مو روی موی خیس، ارزیابی عملکرد",
    credit: "Pexels",
  },
  "soapmaking-chemistry-and-lab-equipment": {
    src: "/images/courses/soapmaking-chemistry-and-lab-equipment.webp",
    alt: "ساختار لانه‌زنبوری موم طبیعی، مواد اولیهٔ شیمی صابونی‌شدن",
    credit: "Pexels",
  },
  "cold-process-soap-formulation": {
    src: "/images/courses/cold-process-soap-formulation.webp",
    alt: "قالب‌های صابون دست‌ساز رنگی روی سطح چوبی، صابون‌سازی سرد",
    credit: "Pexels",
  },
  "hot-process-soapmaking": {
    src: "/images/courses/hot-process-soapmaking.webp",
    alt: "صابون‌های کرمی روی پارچهٔ طبیعی، صابون‌سازی گرم و فاز کامل ژل",
    credit: "Pexels",
  },
  "soap-fragrance-and-essential-oils": {
    src: "/images/courses/soap-fragrance-and-essential-oils.webp",
    alt: "بطری اسانس اسطوخودوس میان گل‌های خشک، عطردهی محصولات صابونی",
    credit: "Pexels",
  },
  "skin-care-performance-testing": {
    src: "/images/courses/skin-care-performance-testing.webp",
    alt: "بررسی پوست صورت در آینه، ارزیابی بالینی و عملکرد فرمول‌ها روی پوست",
    credit: "Pexels",
  },
};

/** Visuel d'une formation, ou `null` si le slug n'a pas d'image dédiée. */
export function visuelCours(slug: string | undefined): VisuelCours | null {
  if (!slug) return null;
  return VISUELS[slug] ?? null;
}

/** Repli JPEG d'un WebP (mêmes dimensions, pour les clients sans WebP). */
export function srcRepli(src: string): string {
  return src.replace(/\.webp$/, ".jpg");
}

/** Nombre de visuels déclarés — utilisé par les tests de cohérence. */
export const NOMBRE_VISUELS_COURS = Object.keys(VISUELS).length;
