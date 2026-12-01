import type { Metadata } from "next";
import Link from "next/link";
import Icon from "@/components/Icon";
import JsonLd from "@/components/JsonLd";
import RechercheIngredients, { type IngredientResume } from "@/components/RechercheIngredients";
import { alternates, descriptionSeo, titreSeo, SITE_URL } from "@/lib/seo";
import { num } from "@/lib/store";
import {
  BASE_DANESHNAMEH,
  BASE_INGREDIENTS_KGB,
  imageCategorieIngredient,
  imagePortailDaneshnameh,
  lireIngredients,
  lireCategoriesIngredients,
} from "@/lib/encyclopedie";

/**
 * ورودی دایرة‌المعارف مواد اولیه (سطح ۲) — بازطراحی بصری ۱۴۰۵/۰۸.
 *
 * جست‌وجوی INCI + CAS + مترادف‌ها + فارسی در مرورگر انجام می‌شود
 * (مجموعهٔ داده از سرور پاس می‌شود — بدون وابستگی به پایگاه داده،
 * سازگار با build بدون DATABASE_URL). دعوت به صفحۀ مواد هم برای
 * موتور جست‌وجو است (همهٔ URLها در DOM نهایی حاضرند) و هم برای
 * کاربرِ بدون کلیک (آرشیو خلاصه در پایین صفحه خزش را کامل می‌کند).
 */

type Recherche = { categorie?: string };

const TITRE = titreSeo("دایرة‌المعارف مواد اولیۀ آرایشی — INCI و CAS و ایمنی | زیبولوژی");
const DESCRIPTION = descriptionSeo(
  "برگۀ علمی مواد اولیۀ فرمولاسیون : نام INCI، شمارۀ CAS، ساختار و مترادف‌ها، رفتار در فرمول، جمع‌بندی‌های CIR و SCCS و امتیاز EWG با تاریخ تأیید — قابل جست‌وجو با فارسی و انگلیسی.",
);

export const metadata: Metadata = {
  ...alternates(BASE_INGREDIENTS_KGB),
  title: TITRE,
  description: DESCRIPTION,
  openGraph: { type: "website", locale: "fa_IR", url: BASE_INGREDIENTS_KGB, siteName: "زیبولوژی", title: TITRE, description: DESCRIPTION },
};

export default async function PageIngredients({ searchParams }: { searchParams: Promise<Recherche> }) {
  const { categorie } = await searchParams;
  const cats = lireCategoriesIngredients();
  const categorieInitiale = cats.some((c) => c.slug === categorie) ? categorie : undefined;
  const imageHero = imagePortailDaneshnameh("ingredients");

  const publies = lireIngredients().filter((i) => i.publie);

  // خلاصۀ عمومی برای جست‌وجوی مرورگری — بدون متن کامل (سبک).
  const ingredients: IngredientResume[] = publies.map((i) => ({
    slug: i.slug,
    titre: i.synonymes.find((s) => /[\u0600-\u06FF]/.test(s)) ?? i.inci,
    inci: i.inci,
    cas: i.cas,
    resume: i.seo.description,
    fonctions: i.fonctions,
    categories: i.categories,
    champRecherche: [
      i.slug,
      i.inci,
      i.cas,
      i.nomSystematique ?? "",
      ...(i.synonymes ?? []),
      ...(i.fonctions ?? []),
    ]
      .join(" ")
      .toLowerCase(),
  }));

  // دسته‌های بصری : تصویر + شمار مواد منتشرشدۀ هر دسته.
  const categoriesVisuelles = cats.map((c) => ({
    slug: c.slug,
    titre: c.titre,
    titreEn: c.titreEn,
    description: c.description,
    image: imageCategorieIngredient(c.slug),
    nombre: publies.filter((i) => i.categories.includes(c.slug)).length,
  }));

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "دانشنامۀ تخصصی", item: new URL(BASE_DANESHNAMEH, SITE_URL).toString() },
          { "@type": "ListItem", position: 3, name: "مواد اولیه", item: new URL(BASE_INGREDIENTS_KGB, SITE_URL).toString() },
        ],
      },
      {
        "@type": "CollectionPage",
        name: "دایرة‌المعارف مواد اولیۀ زیبولوژی",
        inLanguage: "fa-IR",
        url: new URL(BASE_INGREDIENTS_KGB, SITE_URL).toString(),
        hasPart: ingredients.map((i) => ({
          "@type": "Article",
          name: i.inci,
          url: new URL(`${BASE_INGREDIENTS_KGB}/${i.slug}`, SITE_URL).toString(),
        })),
      },
    ],
  };

  return (
    <main>
      <JsonLd data={jsonLd} />

      <section className="section section--pine">
        <div className="container">
          <nav className="ol-crumbs" aria-label="مسیر صفحه">
            <Link href="/">خانه</Link>
            <span aria-hidden="true">/</span>
            <Link href={BASE_DANESHNAMEH}>دانشنامۀ تخصصی</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">مواد اولیه</span>
          </nav>

          <div className="kgb-hero">
            <div>
              <p className="eyebrow">برگۀ علمی هر ماده</p>
              <h1>دایرة‌المعارف مواد اولیۀ زیبولوژی</h1>
              <p className="lede">
                شناسنامهٔ کامل (INCI، CAS، ساختار، مترادف‌ها)، رفتار در فرمول و ناسازگاری‌ها،
                جمع‌بندی‌های متن‌به‌متن CIR و SCCS، وضعیت مقرراتی اروپا/آمریکا و امتیاز EWG — فقط با
                منبع و تاریخ. با نام فارسی، INCI یا شمارۀ CAS جست‌وجو کنید.
              </p>

              <div className="kgb-stats">
                <span className="kgb-stat">
                  <Icon name="flask" size={15} /> {num(publies.length)} مادۀ علمی
                </span>
                <span className="kgb-stat">
                  <Icon name="book" size={15} /> {num(cats.length)} دستۀ تخصصی
                </span>
                <span className="kgb-stat">
                  <Icon name="search" size={15} /> جست‌وجو با INCI و CAS و مترادف
                </span>
                <span className="kgb-stat">
                  <Icon name="shield-check" size={15} /> جمع‌بندی CIR و SCCS
                </span>
                <span className="kgb-stat">
                  <Icon name="star" size={15} /> امتیاز EWG با منبع و تاریخ
                </span>
              </div>
            </div>

            {imageHero ? (
              <figure className="kgb-hero__media" style={{ margin: 0 }}>
                <img src={imageHero} alt="مواد اولیۀ آرایشی در آزمایشگاه : flacons و پودرها و عصاره‌های گیاهی" width={720} height={400} fetchPriority="high" decoding="async" />
              </figure>
            ) : null}
          </div>
        </div>
      </section>

      <section className="section section--tight">
        <div className="container">
          <p className="eyebrow">کاوش در دسته‌ها</p>
          <h2 style={{ fontSize: "1.4rem", margin: 0 }}>از کدام خانوادۀ مواد اولیه شروع می‌کنید؟</h2>
          <p className="muted" style={{ margin: "8px 0 0" }}>
            روی هر دسته بزنید تا مواد همان خانواده فیلتر شوند؛ جست‌وجوی دقیق‌تر را می‌توانید
            هم‌زمان در نوار جست‌وجو انجام دهید.
          </p>
        </div>
      </section>

      <section className="section section--tight" style={{ paddingBlock: 0 }}>
        <div className="container">
          <RechercheIngredients
            ingredients={ingredients}
            categorieInitiale={categorieInitiale}
            categories={categoriesVisuelles}
          />
        </div>
      </section>

      <div className="section section--tight" />

      <section className="section section--cream">
        <div className="container">
          <p className="eyebrow">آرشیو خلاصه</p>
          <h2 style={{ fontSize: "1.25rem" }}>همهٔ مواد ({num(ingredients.length)})</h2>
          <ul className="kgb-archive">
            {ingredients.map((i) => (
              <li key={i.slug}>
                <Link href={`${BASE_INGREDIENTS_KGB}/${i.slug}`}>
                  {i.titre} <span dir="ltr" className="muted">({i.inci})</span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </section>
    </main>
  );
}
