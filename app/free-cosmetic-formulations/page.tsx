import type { Metadata } from "next";
import Icon from "@/components/Icon";
import PorteTelechargement from "@/components/PorteTelechargement";
import { lireRessourcesPubliees } from "@/lib/ressources-gratuites";
import { alternates, titreSeo, descriptionSeo } from "@/lib/seo";
import { num } from "@/lib/store";

export const dynamic = "force-dynamic";

/* /free-cosmetic-formulations — فرمول‌های رایگان (کمپین‌های بازاریابی).
   دانلود هر فایل فقط پس از تأیید شمارهٔ موبایل با کد پیامکی؛ شماره‌های
   تأییدشده در پنل مدیریت («شماره‌های موبایل») و دفترچه تلفن ملی پیامک
   ثبت می‌شوند. منابع از data/ressources-gratuites.json خوانده می‌شوند. */

const TITRE = titreSeo("فرمول‌های آرایشی و بهداشتی رایگان | دانلود PDF | کاسمتیک‌پرو");
const DESCRIPTION = descriptionSeo(
  "فرمول‌های آمادهٔ آرایشی و بهداشتی به‌صورت PDF رایگان: با تأیید شمارهٔ موبایل فایل را فوراً دریافت کنید — نمونهٔ واقعی از فرمولاسیون حرفه‌ای کاسمتیک‌پرو.",
);

export const metadata: Metadata = {
  title: TITRE,
  description: DESCRIPTION,
  ...alternates("/free-cosmetic-formulations"),
  openGraph: { title: TITRE, description: DESCRIPTION },
};

export default function PageFormulesGratuites() {
  const ressources = lireRessourcesPubliees();

  return (
    <main>
      <section className="section">
        <div className="container" style={{ maxWidth: 880 }}>
          <div className="center" style={{ marginBottom: 32 }}>
            <p className="eyebrow">دانلود رایگان</p>
            <h1>فرمول‌های رایگان آرایشی و بهداشتی</h1>
            <p className="muted" style={{ maxWidth: 640, marginInline: "auto" }}>
              فایل‌های PDF نمونه را رایگان دریافت کنید — کافی است شمارهٔ موبایل خود را با کد پیامکی تأیید کنید.
            </p>
          </div>

          {ressources.length === 0 ? (
            <div className="card" style={{ padding: 32 }}>
              <div className="center">
                <Icon name="flask" size={36} />
                <h2 style={{ fontSize: "1.2rem", margin: "12px 0 6px" }}>به‌زودی…</h2>
                <p className="muted" style={{ margin: 0 }}>
                  فرمول‌های رایگان جدید به‌تدریج در همین صفحه منتشر می‌شوند.
                </p>
              </div>
            </div>
          ) : (
            <div className="grid grid--2">
              {ressources.map((r) => (
                <article key={r.slug} className="card" style={{ padding: 24, display: "flex", flexDirection: "column", gap: 14 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                    <Icon name="file-text" size={22} />
                    <h2 style={{ fontSize: "1.08rem", margin: 0 }}>{r.titre}</h2>
                  </div>
                  <p className="muted" style={{ margin: 0, flex: 1 }}>
                    {r.description}
                  </p>
                  <PorteTelechargement slug={r.slug} />
                </article>
              ))}
            </div>
          )}

          <p className="muted center" style={{ marginTop: 24, fontSize: "0.82rem" }}>
            {num(ressources.length)} منبع رایگان — دانلود پس از تأیید شمارهٔ موبایل با کد پیامکی.
          </p>
        </div>
      </section>
    </main>
  );
}
