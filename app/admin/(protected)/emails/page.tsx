import { lireEmailsEnvoyes, modeEmail } from "@/lib/email";
import { exigerAdminPage } from "@/lib/admin-page";
import { envoyerEmailAdmin } from "@/app/admin/actions";
import { num } from "@/lib/store";

export const dynamic = "force-dynamic";

export const metadata = {
  robots: { index: false, follow: false },
};

/** تاریخ + ساعت فارسی برای تاریخچه. */
function quandFa(instant: number): string {
  const d = new Date(instant);
  if (Number.isNaN(d.getTime())) return "—";
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium", timeStyle: "short" }).format(d);
}

/**
 * /admin/emails — ارسال ایمیل دستی از سرویس اختصاصی سایت.
 *
 * فرستندهٔ ثابت برند (dr.aria@zibology.ir)؛ هر ارسال در جدول
 * emails_envoyes ثبت می‌شود (گیرنده/موضوع/زمان/وضعیت — بدون متن کامل).
 * سرویس در «dev» است تا کد «dev» چاپ شود (برای تست) و در «live» واقعاً
 * ارسال می‌کند — تنظیم در .env (بخش EMAIL_*).
 */
export default async function AdminEmailsPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;

  const historique = await lireEmailsEnvoyes(50).catch(() => []);
  const serviceActif = modeEmail() === "live";

  return (
    <>
      <header className="adm-head">
        <div>
          <p className="eyebrow" style={{ margin: "0 0 4px" }}>پنل مدیریت</p>
          <h1 style={{ margin: 0, fontSize: "1.5rem" }}>ارسال ایمیل</h1>
          <p className="meta" style={{ margin: "6px 0 0" }}>
            ارسال از میل‌سرویس اختصاصی سایت — فرستنده: <span dir="ltr">dr.aria@zibology.ir</span>
            {serviceActif ? (
              <span className="adm-badge" style={{ marginInlineStart: 8, background: "#1a7f37" }}>فعال</span>
            ) : (
              <span className="adm-badge" style={{ marginInlineStart: 8, background: "#b3261e" }}>حالت dev</span>
            )}
          </p>
        </div>
      </header>

      {params.message && (
        <div className={`alert ${params.etat === "ok" ? "alert--ok" : "alert--ko"}`} role="status">
          {params.message}
        </div>
      )}

      {!serviceActif && (
        <div className="alert" role="note" style={{ borderColor: "#d9a441", background: "#fdf6e9" }}>
          سرویس ایمیل در «حالت dev» است: ایمیل‌ها واقعاً ارسال نمی‌شوند و متن/کدها فقط
          در لاگ سرور (<span dir="ltr">docker compose logs web</span>) دیده می‌شوند. برای
          فعال‌سازی واقعی، بخش <span dir="ltr">EMAIL_*</span> در <span dir="ltr">.env</span> را
          مطابق راهنمای همان فایل پر کنید و کانتینر را ری‌استارت کنید.
        </div>
      )}

      <form action={envoyerEmailAdmin} className="adm-panel" style={{ display: "grid", gap: 14 }}>
        <label className="field">
          <span style={{ fontWeight: 700 }}>گیرنده (نشانی ایمیل)</span>
          <input name="destinataire" type="email" dir="ltr" required placeholder="name@example.com" />
        </label>
        <label className="field">
          <span style={{ fontWeight: 700 }}>موضوع</span>
          <input name="sujet" required maxLength={150} placeholder="موضوع ایمیل" />
        </label>
        <label className="field">
          <span style={{ fontWeight: 700 }}>متن ایمیل</span>
          <textarea name="texte" required rows={8} maxLength={20000} placeholder="متن پیام…" style={{ width: "100%" }} />
        </label>
        <div>
          <button type="submit" className="btn btn--primary">
            ارسال ایمیل
          </button>
          <span className="meta" style={{ marginInlineStart: 10 }}>
            سقف: {num(10)} ارسال در {num(10)} دقیقه
          </span>
        </div>
      </form>

      <section className="adm-panel" style={{ marginTop: 22 }}>
        <h2 style={{ margin: "0 0 12px", fontSize: "1.15rem" }}>
          تاریخچهٔ ارسال ({num(historique.length)} مورد اخیر)
        </h2>
        {historique.length === 0 ? (
          <p className="meta" style={{ margin: 0 }}>هنوز ایمیلی ارسال نشده است.</p>
        ) : (
          <div className="table-scroll">
            <table className="table">
              <thead>
                <tr>
                  <th>زمان</th>
                  <th>گیرنده</th>
                  <th>موضوع</th>
                  <th>وضعیت</th>
                </tr>
              </thead>
              <tbody>
                {historique.map((e) => (
                  <tr key={e.id}>
                    <td>{quandFa(e.instant)}</td>
                    <td dir="ltr">{e.destinataire}</td>
                    <td>{e.sujet}</td>
                    <td>
                      {e.statut === "envoye" ? (
                        <span className="adm-badge" style={{ background: "#1a7f37" }}>ارسال‌شده</span>
                      ) : (
                        <span className="adm-badge" style={{ background: "#b3261e" }}>ناموفق</span>
                      )}
                      {e.erreur && <small className="meta" style={{ display: "block" }}>{e.erreur}</small>}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </>
  );
}
