import Link from "next/link";
import {
  basculerPublicationLivre,
  enregistrerLivreAdmin,
  supprimerLivreAdmin,
} from "../../actions";
import BoutonSuppression from "./BoutonSuppression";
import { lireLivre, lireLivres } from "@/lib/catalog";
import { ventesParSlug } from "@/lib/purchase";
import { num, toman } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";

export const dynamic = "force-dynamic";

const COULEURS = [
  { cle: "laiton", nom: "طلایی" },
  { cle: "pin", nom: "سبز کاجی" },
  { cle: "argile", nom: "خاکی" },
  { cle: "prune", nom: "آلویی" },
  { cle: "sauge", nom: "مریم‌گلی" },
  { cle: "encre", nom: "تیره" },
];

const FORMATS = ["PDF", "PDF + ePub", "ePub", "Zip"];

export default async function AdminBooksPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string; edition?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;
  const livres = lireLivres();
  const ventes = await ventesParSlug("book");
  const enEdition = params.edition ? lireLivre(params.edition) : null;

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>کتاب‌ها و کتابخانه</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            کاتالوگ فروشگاه، فایل‌های فروشی و سوابق دانلود. کتاب‌های منتشرشده بلافاصله در /books نمایش داده می‌شوند.
          </p>
        </div>
      </div>

      {params.etat && (
        <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")} role="status">
          {params.message || (params.etat === "ok" ? "ذخیره شد." : "خطایی رخ داد.")}
        </div>
      )}

      {/* فرم ایجاد / ویرایش */}
      <div style={{ background: "var(--white)", border: "1px solid var(--line)", borderRadius: 16, padding: "22px 24px", marginBottom: 24 }}>
        <h3>
          {enEdition ? "ویرایش کتاب" : "افزودن کتاب جدید"}
        </h3>
        <p className="muted" style={{ margin: "0 0 18px", fontSize: "0.87rem" }}>
          فایل فروشی (PDF/ePub/zip تا ۶۰ مگابایت) را بارگذاری کنید؛ فایل خصوصی می‌ماند و فقط خریداران می‌توانند دانلود کنند.
        </p>

        <form action={enregistrerLivreAdmin}>
          <input type="hidden" name="slug" value={enEdition ? enEdition.slug : ""} />

          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
            <label className="field">
              <span>عنوان کتاب *</span>
              <input type="text" name="titre" required defaultValue={enEdition?.titre || ""} />
            </label>
            <label className="field">
              <span>نشانی عمومی انگلیسی * {enEdition ? "(پس از انتشار ثابت است)" : ""}</span>
              <input
                type="text"
                name="urlSlug"
                required
                pattern="[a-z0-9]+(?:-[a-z0-9]+)*"
                title="فقط حروف کوچک انگلیسی، عدد و خط تیره"
                dir="ltr"
                readOnly={Boolean(enEdition)}
                defaultValue={enEdition?.urlSlug || enEdition?.slug || ""}
                placeholder="مثلاً cosmetic-product-registration"
              />
              <small>آدرس عمومی /books/…؛ شناسه‌های خرید و فایل جداگانه و ثابت می‌مانند.</small>
            </label>
            <label className="field">
              <span>زیرعنوان</span>
              <input type="text" name="sousTitre" defaultValue={enEdition?.sousTitre || ""} />
            </label>
            <label className="field">
              <span>نویسنده</span>
              <input type="text" name="auteur" defaultValue={enEdition?.auteur || ""} />
            </label>
            <label className="field">
              <span>تصویر جلد (اختیاری)</span>
              <input type="text" name="couverture" defaultValue={enEdition?.couverture || ""} placeholder="/images/cover.jpg — در غیر این صورت جلد طراحی می‌شود" />
            </label>
          </div>

          <label className="field">
            <span>خلاصه (روی کارت‌ها)</span>
            <textarea name="resume" style={{ minHeight: 80 }} defaultValue={enEdition?.resume || ""} />
          </label>
          <label className="field">
            <span>توضیحات (پاراگراف‌ها با خط خالی جدا شوند)</span>
            <textarea name="description" style={{ minHeight: 140 }} defaultValue={enEdition?.description || ""} />
          </label>
          <label className="field">
            <span>فهرست مطالب (هر خط یک مورد)</span>
            <textarea name="sommaire" style={{ minHeight: 100 }} defaultValue={(enEdition?.sommaire || []).join("\n")} />
          </label>

          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr 1fr", gap: 16 }}>
            <label className="field">
              <span>قیمت (تومان) *</span>
              <input type="number" name="prix" min="0" defaultValue={enEdition?.prix ?? 190000} />
            </label>
            <label className="field">
              <span>تعداد صفحات</span>
              <input type="number" name="pages" min="0" defaultValue={enEdition?.pages || 0} />
            </label>
            <label className="field">
              <span>فرمت</span>
              <select name="format" defaultValue={enEdition?.format || "PDF"}>
                {FORMATS.map((f) => (
                  <option key={f} value={f}>
                    {f}
                  </option>
                ))}
              </select>
            </label>
            <label className="field">
              <span>رنگ جلد</span>
              <select name="couleur" defaultValue={enEdition?.couleur || "laiton"}>
                {COULEURS.map((c) => (
                  <option key={c.cle} value={c.cle}>
                    {c.nom}
                  </option>
                ))}
              </select>
            </label>
          </div>

          <label className="field">
            <span>
              فایل فروشی{" "}
              {enEdition?.fichier ? "(فعلی: " + enEdition.fichier + " — بارگذاری جدید جایگزین می‌کند)" : "(PDF، ePub یا zip)"}
            </span>
            <input type="file" name="fichier" accept=".pdf,.epub,.zip" />
            <small>
              فایل خصوصی در content/books ذخیره می‌شود و هرگز در public قرار نمی‌گیرد.
              برای کتاب‌هایی که نسخهٔ رسمی در content/livres دارند، دانلود مشتری فقط از PDF رسمی همان پوشه انجام می‌شود؛
              برای انتشار و جایگزینی نسخهٔ مشتری، PDF رسمی را در مسیر انتشار کتاب به‌روزرسانی کنید.
            </small>
          </label>

          <label style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 16, fontSize: "0.92rem" }}>
            <input type="checkbox" name="publie" defaultChecked={enEdition ? enEdition.publie : true} />
            <span>در فروشگاه منتشر شود (قابل مشاهده و خرید)</span>
          </label>

          <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
            <button className="btn btn--primary" type="submit">
              {enEdition ? "ذخیره تغییرات" : "ایجاد کتاب"}
            </button>
            {enEdition && (
              <Link href="/admin/books" className="btn btn--ghost">
                انصراف
              </Link>
            )}
          </div>
        </form>
      </div>

      {/* کاتالوگ */}
      <div className="adm-panel" style={{ marginBlockEnd: 0 }}>
        <h3 style={{ fontFamily: "var(--serif)", fontSize: "1.15rem", margin: "0 0 14px" }}>کاتالوگ</h3>
        {livres.length === 0 ? (
          <p className="muted">هنوز کتابی ثبت نشده است.</p>
        ) : (
          <div style={{ overflowX: "auto" }}>
            <table className="table">
              <thead>
                <tr>
                  <th>کتاب</th>
                  <th>قیمت</th>
                  <th>فروش</th>
                  <th>فایل</th>
                  <th>وضعیت</th>
                  <th>عملیات</th>
                </tr>
              </thead>
              <tbody>
                {livres.map((l) => (
                  <tr key={l.slug}>
                    <td>
                      <strong>{l.titre}</strong>
                      <div className="meta">
                        /books/{l.urlSlug || l.slug} · {num(l.pages)} صفحه · {l.format}
                      </div>
                    </td>
                    <td>{typeof l.prix === "number" ? toman(l.prix) : "—"}</td>
                    <td>{num(ventes[l.slug] || 0)}</td>
                    <td>
                      {l.fichier ? (
                        <span className="pill pill--ok">{l.fichier}</span>
                      ) : (
                        <span className="pill pill--wait">در انتظار فایل</span>
                      )}
                    </td>
                    <td>
                      {l.publie ? <span className="pill pill--ok">منتشرشده</span> : <span className="pill">پنهان</span>}
                    </td>
                    <td>
                      <div style={{ display: "flex", gap: 6, flexWrap: "wrap" }}>
                        <Link
                          href={"/admin/books?edition=" + encodeURIComponent(l.slug)}
                          className="btn btn--ghost btn--sm"
                        >
                          ویرایش
                        </Link>
                        <form action={basculerPublicationLivre}>
                          <input type="hidden" name="slug" value={l.slug} />
                          <button className="btn btn--light btn--sm" type="submit">
                            {l.publie ? "پنهان کردن" : "انتشار"}
                          </button>
                        </form>
                        <BoutonSuppression
                          action={supprimerLivreAdmin}
                          slug={l.slug}
                          question="این کتاب برای همیشه از کاتالوگ حذف شود؟"
                        />
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </>
  );
}
