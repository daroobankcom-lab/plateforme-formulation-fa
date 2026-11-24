import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import JsonLd from "@/components/JsonLd";
import { alternates, descriptionSeo, titreSeo, SITE_URL } from "@/lib/seo";
import { num, dateFa } from "@/lib/store";
import {
  BASE_DANESHNAMEH,
  BASE_FORMULATIONS_KGB,
  urlCategorieFormulation,
  urlFormulation,
  lireCategoriesFormulations,
  formulationsParCategorie,
} from "@/lib/encyclopedie";

type Params = { categorie: string };

/**
 * صفحۀ یک دستۀ فرمولاسیون (ورودی سطح ۳) : توضیح دسته + زیرمجموعه‌ها +
 * فرمول‌های منتشرشدۀ همان دسته. generateStaticParams از روی همان فایل
 * دادهٔ منبع ساخته می‌شود — هیچ مسیر پویای بی‌داده‌ای وجود ندارد.
 */

export function generateStaticParams(): Params[] {
  return lireCategoriesFormulations().map((c) => ({ categorie: c.slug }));
}

export const dynamicParams = false;

export async function generateMetadata({ params }: { params: Promise<Params> }): Promise<Metadata> {
  const { categorie } = await params;
  const c = lireCategoriesFormulations().find((x) => x.slug === categorie);
  if (!c) return { title: "دسته یافت نشد | زیبولوژی" };
  const chemin = urlCategorieFormulation(c.slug);
  return {
    ...alternates(chemin),
    title: titreSeo(`${c.titre} — فرمولاسیون مرجع | زیبولوژی`),
    description: descriptionSeo(c.description),
    openGraph: { type: "website", locale: "fa_IR", url: chemin, siteName: "زیبولوژی" },
  };
}

export default async function PageCategorieFormulation({ params }: { params: Promise<Params> }) {
  const { categorie } = await params;
  const cat = lireCategoriesFormulations().find((x) => x.slug === categorie);
  if (!cat) notFound();

  const formulations = formulationsParCategorie(cat.slug);

  const jsonLd = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: "خانه", item: new URL("/", SITE_URL).toString() },
          { "@type": "ListItem", position: 2, name: "دانشنامۀ تخصصی", item: new URL(BASE_DANESHNAMEH, SITE_URL).toString() },
          { "@type": "ListItem", position: 3, name: "کتابخانۀ فرمولاسیون", item: new URL(BASE_FORMULATIONS_KGB, SITE_URL).toString() },
          { "@type": "ListItem", position: 4, name: cat.titre, item: new URL(urlCategorieFormulation(cat.slug), SITE_URL).toString() },
        ],
      },
      {
        "@type": "CollectionPage",
        name: cat.titre,
        description: cat.description,
        inLanguage: "fa-IR",
        url: new URL(urlCategorieFormulation(cat.slug), SITE_URL).toString(),
        hasPart: formulations.map((f) => ({
          "@type": "Article",
          name: f.titre,
          url: new URL(urlFormulation(cat.slug, f.slug), SITE_URL).toString(),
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
            <Link href={BASE_FORMULATIONS_KGB}>کتابخانۀ فرمولاسیون</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">{cat.titre}</span>
          </nav>

          <p className="eyebrow">{cat.titreEn}</p>
          <h1>{cat.titre}</h1>
          <p className="lede">{cat.description}</p>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <p className="eyebrow">ساختار دسته</p>
          <h2 style={{ fontSize: "1.3rem" }}>زیرمجموعه‌ها</h2>
          <div className="grid grid--3" style={{ marginTop: 16 }}>
            {(cat.sousCategories ?? []).map((sc) => (
              <div key={sc.slug} className="card" style={{ padding: 16 }}>
                <h3 style={{ fontSize: "0.98rem", margin: 0 }}>{sc.titre}</h3>
                <p className="muted" style={{ fontSize: "0.84rem", margin: "8px 0 0" }}>{sc.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="section section--cream">
        <div className="container">
          <p className="eyebrow">فرمول‌های این دسته</p>
          <h2 style={{ fontSize: "1.3rem" }}>
            فرمول‌ها {formulations.length > 0 && <span className="muted">({num(formulations.length)})</span>}
          </h2>

          {formulations.length === 0 ? (
            <div className="card" style={{ padding: 26, marginTop: 16 }}>
              <p className="muted" style={{ margin: 0 }}>
                فرمول‌های این دسته در حال تدوین است و به‌ترتیب اولویت اضافه می‌شود. فعلاً دسته‌های
                «ضدآفتاب» دو فرمول مرجع منتشرشده دارند.
              </p>
            </div>
          ) : (
            <div className="grid grid--2" style={{ marginTop: 16 }}>
              {formulations.map((f) => (
                <article key={f.slug} className="card" style={{ padding: 22, display: "flex", flexDirection: "column", gap: 10 }}>
                  <h3 style={{ fontSize: "1.02rem", margin: 0 }}>
                    <Link href={urlFormulation(cat.slug, f.slug)}>{f.titre}</Link>
                  </h3>
                  <p className="muted" style={{ margin: 0, flex: 1 }}>{f.resume}</p>
                  <p style={{ margin: 0, fontSize: "0.8rem" }} className="muted">
                    زیرمجموعه : {f.sousCategorie} · بازبینی {dateFa(f.revision.derniereRevision)}
                  </p>
                  <Link href={urlFormulation(cat.slug, f.slug)} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                    مطالعۀ فرمول کامل
                  </Link>
                </article>
              ))}
            </div>
          )}
        </div>
      </section>
    </main>
  );
}
