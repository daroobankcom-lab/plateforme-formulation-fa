import {
  approuverVarianteAdmin,
  enregistrerArticleAdmin,
  enregistrerPublicationManuelleAdmin,
  enregistrerVarianteAdmin,
  genererDistributionAdmin,
  publierVarianteAdmin,
} from "../../actions";
import { lireTousArticles, type Article } from "@/lib/catalog";
import { configurationPlateforme, empreinteArticle, lireVariantes, plateforme, PLATEFORMES } from "@/lib/distribution";
import { dateCourtFa, num } from "@/lib/store";
import CopyButton from "./CopyButton";

export const dynamic = "force-dynamic";

function contenuArticle(a?: Article | null): string {
  if (!a) return "";
  return a.blocs.map((b) => {
    if (b.t === "img") return `![${b.alt}](${b.src}${b.legende ? ` "${b.legende}"` : ""})`;
    if (b.t === "h2") return "## " + b.c;
    if (b.t === "h3") return "### " + b.c;
    if (b.t === "quote") return "> " + b.c;
    if (b.t === "ul") return b.items.map((x) => "- " + x).join("\n");
    return b.c;
  }).join("\n\n");
}

const ETATS: Record<string, string> = {
  a_generer: "در انتظار تولید", brouillon: "نیازمند بازبینی", approuve: "تأییدشده", publie: "منتشرشده", echec: "خطا",
};

export default async function DistributionPage({ searchParams }: {
  searchParams: Promise<{ etat?: string; message?: string; article?: string; edition?: string }>;
}) {
  const params = await searchParams;
  const articles = lireTousArticles();
  const selection = params.article || articles.find((a) => a.publie)?.slug || articles[0]?.slug || "";
  const article = articles.find((a) => a.slug === selection);
  const enEdition = params.edition ? articles.find((a) => a.slug === params.edition) : null;
  const variantes = selection ? lireVariantes(selection) : [];

  return <>
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", flexWrap: "wrap", gap: 12, marginBottom: 20 }}>
      <div>
        <h2 style={{ fontFamily: "var(--serif)", fontSize: "1.55rem", margin: 0 }}>مرکز انتشار چندکاناله</h2>
        <p className="muted" style={{ margin: 0, fontSize: ".9rem" }}>مقاله اصلی را منتشر، نسخه فارسی هر کانال را با OmniRoute تولید و پس از بازبینی توزیع کنید.</p>
      </div>
      <span className="pill pill--ok">{num(PLATEFORMES.length)} مقصد انتشار</span>
    </div>

    {params.etat && <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")} role="status">{params.message}</div>}
    <div className="alert alert--info">هیچ مدلی مستقیماً فراخوانی نمی‌شود: تمام تولیدها فقط از درگاه خصوصی <strong>OmniRoute</strong> و نام مستعار <code>fa-editorial</code> عبور می‌کنند. انتشار خودکار نیز همیشه پس از تأیید انسانی فعال است.</div>

    <details className="admin-panel" open={!articles.length || Boolean(enEdition)} style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "18px 22px", marginBottom: 22 }}>
      <summary style={{ cursor: "pointer", fontWeight: 800 }}>{enEdition ? "ویرایش مقاله اصلی" : "نوشتن مقاله اصلی جدید"}</summary>
      <form action={enregistrerArticleAdmin} style={{ marginTop: 18 }}>
        <input type="hidden" name="slug" value={enEdition?.slug || ""} />
        <div className="admin-form-grid">
          <label className="field"><span>عنوان فارسی *</span><input name="titre" required defaultValue={enEdition?.titre || ""} /></label>
          <label className="field"><span>نامک لاتین (فقط هنگام ایجاد)</span><input name="slugSouhaite" dir="ltr" placeholder="how-to-formulate" disabled={Boolean(enEdition)} /></label>
          <label className="field"><span>دسته‌بندی</span><input name="categorie" defaultValue={enEdition?.categorie || "آموزش"} /></label>
          <label className="field"><span>تاریخ</span><input type="date" name="date" defaultValue={enEdition?.date || new Date().toISOString().slice(0, 10)} /></label>
          <label className="field"><span>نویسنده</span><input name="auteur" defaultValue={enEdition?.auteur || "گروه آموزشی کاسمتیک‌پرو"} /></label>
        </div>
        <label className="field"><span>خلاصه</span><textarea name="extrait" required style={{ minHeight: 80 }} defaultValue={enEdition?.extrait || ""} /></label>
        <label className="field"><span>متن مقاله *</span><textarea name="contenu" required style={{ minHeight: 260 }} defaultValue={contenuArticle(enEdition)} /><small>برای تیتر از ##، برای نقل‌قول از &gt; و برای فهرست از - استفاده کنید. پاراگراف‌ها را با یک خط خالی جدا کنید.</small></label>
        <label style={{ display: "flex", gap: 8, alignItems: "center", marginBottom: 16 }}><input type="checkbox" name="publie" defaultChecked={enEdition ? enEdition.publie : false} /> انتشار مقاله اصلی و آماده‌سازی برای توزیع</label>
        <div style={{ display: "flex", gap: 8 }}><button className="btn btn--primary" type="submit">ذخیره مقاله</button>{enEdition && <a className="btn btn--ghost" href="/admin/distribution">انصراف</a>}</div>
      </form>
    </details>

    {articles.length > 0 && <>
      <div className="admin-panel" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "18px 22px", marginBottom: 22 }}>
        <h3 style={{ fontSize: "1.1rem", marginBottom: 12 }}>انتخاب مقاله و تولید نسخه</h3>
        <form method="get" className="admin-inline-form">
          <label className="field" style={{ margin: 0, flex: 1 }}><span>مقاله اصلی</span><select name="article" defaultValue={selection}>{articles.map((a) => <option value={a.slug} key={a.slug}>{a.publie ? "● " : "○ پیش‌نویس — "}{a.titre}</option>)}</select></label>
          <button className="btn btn--ghost btn--sm" type="submit">نمایش</button>
          {article && <a href={`/admin/distribution?edition=${encodeURIComponent(article.slug)}&article=${encodeURIComponent(article.slug)}`} className="btn btn--light btn--sm">ویرایش اصل</a>}
          {article?.publie && <a href={`/blog/${article.slug}`} target="_blank" className="btn btn--light btn--sm">مشاهده اصل ↗</a>}
        </form>
        {article && <form action={genererDistributionAdmin} className="admin-inline-form" style={{ marginTop: 16, paddingTop: 16, borderTop: "1px solid var(--line)" }}>
          <input type="hidden" name="articleSlug" value={article.slug} />
          <label className="field" style={{ margin: 0, flex: 1 }}><span>مقصد</span><select name="plateforme" defaultValue="telegram">{PLATEFORMES.map((p) => <option key={p.id} value={p.id}>{p.nom} — {p.mode === "api" ? "API رسمی" : "انتشار دستی"}</option>)}</select></label>
          <button className="btn btn--primary btn--sm" type="submit" disabled={!article.publie}>تولید با OmniRoute</button>
        </form>}
        {article && !article.publie && <p className="alert alert--ko" style={{ marginTop: 14, marginBottom: 0 }}>این مقاله هنوز پیش‌نویس است؛ ابتدا اصل مقاله را منتشر کنید.</p>}
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit,minmax(210px,1fr))", gap: 10, marginBottom: 24 }}>
        {PLATEFORMES.map((p) => { const cfg = configurationPlateforme(p); const v = variantes.find((x) => x.plateforme === p.id); return <div key={p.id} style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 12, padding: 14 }}>
          <div style={{ display: "flex", justifyContent: "space-between", gap: 8 }}><strong>{p.nom}</strong><span className={"pill " + (v?.etat === "publie" ? "pill--ok" : "pill--wait")}>{v ? ETATS[v.etat] : "تولید نشده"}</span></div>
          <div className="meta" style={{ marginTop: 7 }}>{p.mode === "api" ? (cfg.prete ? "API آماده" : "نیازمند تنظیمات API") : "کپی و انتشار دستی"}</div>
        </div>; })}
      </div>

      <h3 style={{ fontSize: "1.2rem", marginBottom: 12 }}>پیش‌نویس‌ها و سوابق</h3>
      {variantes.length === 0 ? <div className="alert alert--info">برای این مقاله هنوز نسخه‌ای تولید نشده است. مقصد را انتخاب و تولید را آغاز کنید.</div> : variantes.map((v) => { const p = plateforme(v.plateforme)!; const cfg = configurationPlateforme(p); const obsolete = !article || v.revision !== empreinteArticle(article); return <article key={v.id} className="admin-panel" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "20px 22px", marginBottom: 16 }}>
        <div style={{ display: "flex", justifyContent: "space-between", gap: 12, flexWrap: "wrap", marginBottom: 14 }}>
          <div><h3 style={{ fontSize: "1.1rem", margin: 0 }}>{p.nom}</h3><span className="meta">{p.mode === "api" ? "API رسمی" : "گردش‌کار دستی"} · {dateCourtFa(v.majLe)} · OmniRoute/{v.provenance.alias}</span></div>
          <span className={"pill " + (v.etat === "publie" ? "pill--ok" : "pill--wait")}>{ETATS[v.etat]}</span>
        </div>
        {v.erreur && <div className="alert alert--ko">{v.erreur}</div>}
        {obsolete && <div className="alert alert--ko">مقاله اصلی پس از تولید این نسخه تغییر کرده است. این نسخه قابل انتشار نیست؛ دوباره آن را با OmniRoute تولید کنید.</div>}
        <form action={enregistrerVarianteAdmin}>
          <input type="hidden" name="id" value={v.id} />
          <label className="field"><span>عنوان</span><input name="titre" defaultValue={v.titre} /></label>
          <label className="field"><span>متن فارسی</span><textarea name="corps" style={{ minHeight: 180 }} defaultValue={v.corps} /></label>
          <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}><button className="btn btn--ghost btn--sm" type="submit">ذخیره ویرایش</button><CopyButton texte={`${v.titre}\n\n${v.corps}\n\n${v.hashtags.join(" ")}`} /></div>
        </form>
        <div style={{ display: "flex", gap: 8, flexWrap: "wrap", marginTop: 12, paddingTop: 12, borderTop: "1px solid var(--line)" }}>
          {!obsolete && v.etat !== "publie" && v.etat !== "approuve" && <form action={approuverVarianteAdmin}><input type="hidden" name="id" value={v.id} /><button className="btn btn--gold btn--sm">تأیید نهایی</button></form>}
          {!obsolete && p.mode === "api" && v.etat === "approuve" && <form action={publierVarianteAdmin}><input type="hidden" name="id" value={v.id} /><button className="btn btn--primary btn--sm" disabled={!cfg.prete}>انتشار با API</button></form>}
          {p.mode === "api" && !cfg.prete && <span className="meta" dir="ltr">Missing: {cfg.manquants.join(", ")}</span>}
          {!obsolete && p.mode === "manuel" && v.etat === "approuve" && <form action={enregistrerPublicationManuelleAdmin} className="admin-inline-form"><input type="hidden" name="id" value={v.id} /><input name="externalUrl" type="url" dir="ltr" placeholder="https://... (اختیاری)" style={{ padding: "9px 12px", border: "1px solid var(--line)", borderRadius: 9 }} /><button className="btn btn--primary btn--sm">ثبت انتشار دستی</button></form>}
          {v.externalUrl && <a className="btn btn--light btn--sm" href={v.externalUrl} target="_blank" rel="noreferrer">مشاهده انتشار ↗</a>}
        </div>
        <p className="meta" style={{ margin: "12px 0 0" }}>{p.aide}</p>
      </article>; })}
    </>}
  </>;
}
