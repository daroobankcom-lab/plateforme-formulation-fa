import type { Metadata } from "next";
import Link from "next/link";
import Icon from "@/components/Icon";
import { alternates, descriptionSeo, titreSeo } from "@/lib/seo";
import { num, dateFa } from "@/lib/store";
import {
  BASE_DANESHNAMEH,
  BASE_FORMULATIONS_KGB,
  urlCategorieFormulation,
  urlFormulation,
  lireCategoriesFormulations,
  lireFormulations,
} from "@/lib/encyclopedie";

/**
 * فهرست کتابخانۀ فرمولاسیون — ورودی سطح ۲.
 *
 * شش دسته با شمارش فرمول‌های منتشرشده + فهرست مستقیم فرمول‌های
 * مرجع (Slug جهانی). هدف : همهٔ URLهای عمیق از فاصلۀ یک کلیک از
 * ورودی قابل‌خزش باشند.
 */

const TITRE = titreSeo("کتابخانۀ فرمولاسیون — فرمول‌های کامل و مرجع | زیبولوژی");
const DESCRIPTION = descriptionSeo(
  "فرمولاسیون‌های مرجع آرایشی-بهداشتی : جدول فاز‌ها، درصد دقیق، رویۀ ساخت گام‌به‌گام، کنترل کیفیت و مراجع ISO/EUR-Lex/FDA — همراه دوره‌های مرتبط آکادمی زیبولوژی.",
);

export const metadata: Metadata = {
  ...alternates(BASE_FORMULATIONS_KGB),
  title: TITRE,
  description: DESCRIPTION,
  openGraph: { type: "website", locale: "fa_IR", url: BASE_FORMULATIONS_KGB, siteName: "زیبولوژی", title: TITRE, description: DESCRIPTION },
};

export default function PageFormulations() {
  const cats = lireCategoriesFormulations();
  const formulations = lireFormulations().filter((f) => f.publie);

  return (
    <main>
      <section className="section section--pine">
        <div className="container">
          <nav className="ol-crumbs" aria-label="مسیر صفحه">
            <Link href="/">خانه</Link>
            <span aria-hidden="true">/</span>
            <Link href={BASE_DANESHNAMEH}>دانشنامۀ تخصصی</Link>
            <span aria-hidden="true">/</span>
            <span aria-current="page">کتابخانۀ فرمولاسیون</span>
          </nav>

          <p className="eyebrow">فرمول‌های کامل</p>
          <h1>کتابخانۀ فرمولاسیون زیبولوژی</h1>
          <p className="lede">
            هر فرمول یک سند فنی کامل است : هدف محصول، معماری فاز‌ها با درصد دقیق، رویۀ ساخت
            صنعتی-آزمایشگاهی، کنترل‌های پذیرش و مراجع مقرراتی. فرمول‌ها با صفحات مواد اولیه و
            دوره‌های واقعی آکادمی به‌هم پیوند خورده‌اند.
          </p>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <p className="eyebrow">دسته‌بندی</p>
          <h2 style={{ fontSize: "1.4rem" }}>دسته‌ها و زیرمجموعه‌ها</h2>
          <div className="grid grid--3" style={{ marginTop: 20 }}>
            {cats.map((c) => {
              const liste = formulations.filter((f) => f.categorie === c.slug);
              return (
                <div key={c.slug} className="card" style={{ padding: 18, display: "flex", flexDirection: "column", gap: 10 }}>
                  <h3 style={{ fontSize: "1rem", margin: 0 }}>
                    <Link href={urlCategorieFormulation(c.slug)}>{c.titre}</Link>
                  </h3>
                  <p className="muted" style={{ fontSize: "0.85rem", margin: 0, flex: 1 }}>
                    {c.description}
                  </p>
                  <ul style={{ margin: 0, paddingRight: 16, fontSize: "0.85rem", display: "grid", gap: 4 }}>
                    {(c.sousCategories ?? []).map((sc) => (
                      <li key={sc.slug}>{sc.titre}</li>
                    ))}
                  </ul>
                  <p className="badge badge--line" style={{ marginTop: 6, display: "inline-block" }}>
                    {liste.length > 0 ? `${num(liste.length)} فرمول` : "در حال توسعه"}
                  </p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      <section className="section section--cream">
        <div className="container">
          <p className="eyebrow">فرمول‌های مرجع</p>
          <h2 style={{ fontSize: "1.4rem" }}>فهرست فرمول‌ها</h2>
          <div className="grid grid--2" style={{ marginTop: 20 }}>
            {formulations.map((f) => (
              <article key={f.slug} className="card" style={{ padding: 22, display: "flex", flexDirection: "column", gap: 10 }}>
                <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                  <Icon name="flask" size={20} />
                  <h3 style={{ fontSize: "1.02rem", margin: 0 }}>
                    <Link href={urlFormulation(f.categorie, f.slug)}>{f.titre}</Link>
                  </h3>
                </div>
                <p className="muted" style={{ margin: 0, flex: 1 }}>{f.resume}</p>
                <p style={{ margin: 0, fontSize: "0.8rem" }} className="muted">
                  نسخۀ {num(f.revision.version)} · بازبینی {dateFa(f.revision.derniereRevision)} ·{" "}
                  {num(f.phases.length)} فاز · {num(f.procedure.length)} گام
                </p>
                <Link href={urlFormulation(f.categorie, f.slug)} className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                  مطالعۀ فرمول کامل
                </Link>
              </article>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
