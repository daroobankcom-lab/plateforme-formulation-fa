import Link from "next/link";
import { num, dateCourtFa } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";
import {
  urlFormulation,
  urlIngredient,
  lireCategoriesFormulations,
  lireFormulations,
  lireIngredients,
  statistiquesKgb,
  lireTelechargementsKgb,
  inventaireKgb,
} from "@/lib/encyclopedie";
import type { FormulationKgb } from "@/lib/encyclopedie";

export const dynamic = "force-dynamic";

/* /admin/encyclopedie — گزارش دانشنامۀ تخصصی.
 *
 * سه پرسش پاسخ داده می‌شود :
 *   ۱) دیتابیس با منبع JSON هم‌گام است؟ (شمارش kgb_* در برابر فایل‌ها)
 *   ۲) چه چیزی دانلود می‌شود؟ (آمار + پرطرفدار‌ها از kgb_telechargements)
 *   ۳) چه کسی اخیراً دانلود کرده؟ (شمارهٔ تأییدشدهٔ OTP، نوع، صفحه، تاریخ)
 *
 * صفحات عمومی دانشنامه از JSON رندر می‌شوند (SSG) و به دیتابیس وابسته
 * نیستند؛ این گزارش صرفاً خواندنی است و هیچ تغییری نمی‌دهد. اگر دیتابیس
 * در دسترس نباشد، صفحه با پیام روشن degrade می‌کند (کرش نمی‌کند). */
export default async function AdminEncyclopediePage() {
  await exigerAdminPage();

  const cats = lireCategoriesFormulations();
  const formulations = lireFormulations().filter((f) => f.publie);
  const ingredients = lireIngredients().filter((i) => i.publie);

  // انتظار JSON: دسته‌ها + زیرمجموعه‌ها / فرمول‌ها / مواد / پیوندها.
  const attendu = {
    categories: cats.reduce((n, c) => n + 1 + (c.sousCategories?.length ?? 0), 0),
    formulations: formulations.length,
    ingredients: ingredients.length,
    liens: formulations.reduce(
      (n, f) =>
        n +
        f.phases.reduce(
          (m, ph) => m + ph.ingredients.filter((i) => i.slug && ingredients.some((x) => x.slug === i.slug)).length,
          0,
        ),
      0,
    ),
  };

  const parSlugFormulation = new Map<string, FormulationKgb>(formulations.map((f) => [f.slug, f]));

  let base: Awaited<ReturnType<typeof inventaireKgb>> | null = null;
  let stats: Awaited<ReturnType<typeof statistiquesKgb>> | null = null;
  let recents: Awaited<ReturnType<typeof lireTelechargementsKgb>> = [];
  let erreurDb: string | null = null;
  try {
    [base, stats, recents] = await Promise.all([
      inventaireKgb(),
      statistiquesKgb(),
      lireTelechargementsKgb(50),
    ]);
  } catch (e) {
    erreurDb = e instanceof Error ? e.message : String(e);
  }

  const synchrone =
    base !== null &&
    base.categories === attendu.categories &&
    base.formulations === attendu.formulations &&
    base.ingredients === attendu.ingredients &&
    base.liens === attendu.liens;

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>دانشنامۀ تخصصی</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            منبع حقیقت : data/encyclopedie/*.json در Git — رندر صفحات SSG و مستقل از دیتابیس؛
            این گزارش فقط خواندنی است.
          </p>
        </div>
      </div>

      {/* ------------------------- هم‌گامی با دیتابیس ------------------------- */}
      <div className="adm-panel">
        <h3 style={{ marginTop: 0, fontSize: "1rem" }}>وضعیت بارگذاری در PostgreSQL</h3>
        {erreurDb ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            دیتابیس در دسترس نیست ({erreurDb}). صفحات عمومی دانشنامه بدون مشکل کار می‌کنند؛ این
            گزارش پس از اتصال دیتابیس کامل می‌شود.
          </p>
        ) : (
          <>
            <p style={{ margin: "0 0 10px" }}>
              {synchrone ? (
                <span className="pill">✓ هم‌گام با منبع</span>
              ) : (
                <span className="pill" style={{ background: "var(--danger-tint, #fde8e8)" }}>
                  نیاز به بارگذاری — دستور پایین صفحه
                </span>
              )}
            </p>
            <div className="table-scroll">
              <table className="table">
                <thead>
                  <tr>
                    <th>جدول</th>
                    <th>در دیتابیس</th>
                    <th>در منبع JSON</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td>kgb_categories</td>
                    <td>{num(base?.categories ?? 0)}</td>
                    <td>{num(attendu.categories)}</td>
                  </tr>
                  <tr>
                    <td>kgb_formulations</td>
                    <td>{num(base?.formulations ?? 0)}</td>
                    <td>{num(attendu.formulations)}</td>
                  </tr>
                  <tr>
                    <td>kgb_ingredients</td>
                    <td>{num(base?.ingredients ?? 0)}</td>
                    <td>{num(attendu.ingredients)}</td>
                  </tr>
                  <tr>
                    <td>kgb_formulation_ingredients</td>
                    <td>{num(base?.liens ?? 0)}</td>
                    <td>{num(attendu.liens)}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </>
        )}
      </div>

      {/* --------------------------- آمار دانلودها --------------------------- */}
      <div className="adm-head" style={{ marginTop: 34 }}>
        <div>
          <h2>دانلودهای PDF پشت دروازۀ OTP</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            {stats
              ? `${num(stats.total)} دانلود — ${num(stats.parType.formulation)} فرمول، ${num(stats.parType.ingredient)} برگۀ ماده`
              : "گزارش آمار پس از اتصال دیتابیس نمایش داده می‌شود."}
          </p>
        </div>
      </div>

      {stats && stats.top.length > 0 && (
        <div className="adm-panel" style={{ marginBlockEnd: 0 }}>
          <h3 style={{ marginTop: 0, fontSize: "1rem" }}>پرتکرارترین صفحات</h3>
          <div className="table-scroll">
            <table className="table">
              <thead>
                <tr>
                  <th>صفحه</th>
                  <th>نوع</th>
                  <th>دانلود</th>
                </tr>
              </thead>
              <tbody>
                {stats.top.map((t) => {
                  const f = t.type === "formulation" ? parSlugFormulation.get(t.slug) : null;
                  return (
                    <tr key={`${t.type}:${t.slug}`}>
                      <td>
                        {f ? (
                          <Link href={urlFormulation(f.categorie, f.slug)}>{f.titre}</Link>
                        ) : (
                          <Link href={urlIngredient(t.slug)}>{t.slug}</Link>
                        )}
                      </td>
                      <td>{t.type === "formulation" ? "فرمول" : "مادۀ اولیه"}</td>
                      <td>
                        <strong>{num(t.total)}</strong>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* --------------------------- دانلودهای اخیر --------------------------- */}
      <div className="adm-head" style={{ marginTop: 34 }}>
        <div>
          <h2>دانلودهای اخیر</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            {num(recents.length)} رکورد آخر (kgb_telechargements)
          </p>
        </div>
      </div>

      <div className="adm-panel" style={{ marginBlockEnd: 0 }}>
        {recents.length === 0 ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            هنوز دانلودی ثبت نشده است. دانلودها پس از تأیید شمارهٔ موبایل (کد پیامکی) در صفحات
            دانشنامه اینجا ثبت می‌شوند.
          </p>
        ) : (
          <div className="table-scroll">
            <table className="table">
              <thead>
                <tr>
                  <th>شمارهٔ موبایل</th>
                  <th>صفحه</th>
                  <th>نوع</th>
                  <th>زمان</th>
                </tr>
              </thead>
              <tbody>
                {recents.map((r) => (
                  <tr key={r.id}>
                    <td dir="ltr" style={{ fontFamily: "monospace", fontSize: "0.85rem" }}>
                      {r.telephone}
                    </td>
                    <td>
                      {r.type === "formulation" && parSlugFormulation.get(r.slug) ? (
                        <Link href={urlFormulation(parSlugFormulation.get(r.slug)!.categorie, r.slug)}>{r.slug}</Link>
                      ) : (
                        <Link href={urlIngredient(r.slug)}>{r.slug}</Link>
                      )}
                    </td>
                    <td>{r.type === "formulation" ? "فرمول" : "مادۀ اولیه"}</td>
                    <td style={{ fontSize: "0.85rem" }}>{dateCourtFa(new Date(r.instant).toISOString())}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* --------------------------- یادآوری دستورها --------------------------- */}
      <div className="adm-panel" style={{ marginTop: 34, background: "var(--surface-2, #f6f4ee)" }}>
        <h3 style={{ marginTop: 0, fontSize: "0.95rem" }}>دستورهای عملیاتی (کپی‌شدنی)</h3>
        <p className="muted" style={{ margin: 0, fontSize: "0.82rem", lineHeight: 2 }}>
          بارگذاری پس از تغییر محتوا (روی سرور) :
          <code dir="ltr" style={{ display: "block", background: "rgba(0,0,0,.06)", padding: "6px 10px", borderRadius: 6 }}>
            docker exec zibology-production node scripts/charger-encyclopedie.mjs
          </code>
          تولید PDF صفحات (روی ماشین دارای Node — خروجی در content/encyclopedie/ کامیت شود) :
          <code dir="ltr" style={{ display: "block", background: "rgba(0,0,0,.06)", padding: "6px 10px", borderRadius: 6 }}>
            node scripts/generer-pdf-encyclopedie.mjs --tous
          </code>
        </p>
      </div>
    </>
  );
}
