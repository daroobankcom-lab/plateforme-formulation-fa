import Link from "next/link";
import { enregistrerVideoAdmin, enregistrerLibraryAdmin, retirerVideoAdmin } from "../../actions";
import { lireCours } from "@/lib/catalog";
import { leconsDuCours } from "@/lib/espace";
import { lireReglage, videosValides, nbVideos, minutesTotal } from "@/lib/videos";
import { num } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";

export const dynamic = "force-dynamic";

/* مدیریت ویدیوهای دوره‌ها — هر درسِ فضای آموزشی می‌تواند یک ویدیوی Bunny
   Stream داشته باشد (پیوند جاسازی، «کتابخانه/شناسه»، یا شناسهٔ GUID). */
export default async function AdminVideosPage({
  searchParams,
}: {
  searchParams: Promise<{ cours?: string; etat?: string; message?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;
  const cours = lireCours();
  const sel = cours.find((c) => c.slug === params.cours) || cours[0];
  if (!sel) {
    return (
      <div className="adm-head">
        <h2>هیچ دوره‌ای در فهرست نیست.</h2>
      </div>
    );
  }

  const reglage = lireReglage(sel.slug);
  const { lecons } = leconsDuCours(sel);
  const n = nbVideos(sel.slug);
  const minutes = minutesTotal(sel.slug);

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>ویدیوهای دوره‌ها</h2>
          <p className="muted" style={{ margin: 0, fontSize: ".9rem" }}>
            برای هر درس از فضای آموزشی، ویدیوی Bunny Stream را وصل کنید. پخش درس‌به‌درس است: دانش‌آموز
            ویدیو را می‌بیند، سپس درس را «انجام‌شده» علامت می‌زند.
          </p>
        </div>
        <span className="pill pill--ok">
          {num(n)} از {num(lecons.length)} درس ویدیو دارد{minutes > 0 ? ` — مجموعاً ≈ ${num(minutes)} دقیقه` : ""}
        </span>
      </div>

      {params.etat && (
        <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")} style={{ marginBlockEnd: 16 }}>
          {params.message || ""}
        </div>
      )}

      <nav className="vid-cours-liste" aria-label="انتخاب دوره">
        {cours.map((c) => (
          <Link
            key={c.slug}
            href={`/admin/videos?cours=${c.slug}`}
            className={"vid-cours" + (c.slug === sel.slug ? " is-active" : "")}
          >
            {c.titre}
            <small>{c.pole}</small>
          </Link>
        ))}
      </nav>

      <section className="adm-panel" style={{ marginBlock: "18px 14px" }}>
        <h3 style={{ marginTop: 0 }}>پیکربندی پیش‌فرض Bunny — {sel.titre}</h3>
        <form action={enregistrerLibraryAdmin} className="vid-form">
          <input type="hidden" name="cours" value={sel.slug} />
          <label>
            شناسهٔ کتابخانه (Library ID)
            <input name="library" defaultValue={reglage.libraryId || ""} placeholder="۱۲۳۴۵" dir="ltr" inputMode="numeric" />
          </label>
          <button type="submit" className="btn btn--primary btn--sm">ذخیره</button>
          <span className="meta">با پر کردن اینفیلد، در هر درس فقط GUID ویدیو کافی است.</span>
        </form>
      </section>

      <div className="vid-table">
        <div className="vid-row vid-row--head">
          <span>درس</span>
          <span>عنوان</span>
          <span>ویدیو (پیوند جاسازی / کتابخانه/شناسه / GUID)</span>
          <span>مدت (دقیقه)</span>
          <span />
        </div>
        {lecons.map((l) => {
          const v = reglage.videos[String(l.id)];
          return (
            <div className="vid-row" key={l.id}>
              <span className="vid-num">{num(l.id)}</span>
              <span className="vid-titre">
                <strong>{l.titre}</strong>
                <small>{l.module}</small>
                {v ? <span className="vid-flag">✓ ویدیو دارد</span> : null}
              </span>
              <form action={enregistrerVideoAdmin} className="vid-form vid-form--cell">
                <input type="hidden" name="cours" value={sel.slug} />
                <input type="hidden" name="lecon" value={l.id} />
                <input name="video" dir="ltr" placeholder={v ? v.embed : "https://iframe.mediadelivery.net/embed/…"} defaultValue="" />
                <input name="duree" type="number" min={1} max={600} dir="ltr" placeholder="30" defaultValue={v?.dureeMin || ""} style={{ inlineSize: "5.5rem" }} />
                <button type="submit" className="btn btn--primary btn--sm">{v ? "به‌روزرسانی" : "اتصال"}</button>
              </form>
              {v ? (
                <form action={retirerVideoAdmin} className="vid-form">
                  <input type="hidden" name="cours" value={sel.slug} />
                  <input type="hidden" name="lecon" value={l.id} />
                  <button type="submit" className="btn btn--ghost btn--sm">حذف ویدیو</button>
                </form>
              ) : (
                <span className="meta">—</span>
              )}
            </div>
          );
        })}
      </div>

      <p className="meta" style={{ marginTop: 14 }}>
        راهنما: در پیشخوان Bunny Stream، برای هر فایل روی «Embed» کپی بگیرید (iframe.mediadelivery.net/embed/…)؛
        در صورت نیاز به محدود کردن دسترسی، گزینهٔ «Domain restriction» را روی دامنهٔ خود تنظیم کنید و
        هاست مربوطه را به CSP (next.config.ts) اضافه کنید.
      </p>
    </>
  );
}
