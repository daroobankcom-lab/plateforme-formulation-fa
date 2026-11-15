import { lireTelephonesVerifies, statistiquesTelephones } from "@/lib/otp";
import { num, dateCourtFa } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";

export const dynamic = "force-dynamic";

/* /admin/phones — شماره‌های موبایل تأییدشده با کد یک‌بارمصرف.
   هر شماره‌ای که کد پیامکی خود را با موفقیت وارد کند (ورود یا دانلودِ
   منبع رایگان) اینجا ثبت می‌شود: منبع، تاریخ‌ها و تعداد تأییدها. */
export default async function AdminPhonesPage() {
  await exigerAdminPage();
  const telephones = lireTelephonesVerifies();
  const stats = statistiquesTelephones();

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>شماره‌های موبایل تأییدشده</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            {num(stats.total)} شماره — {num(stats.login)} از ورود، {num(stats.download)} از دانلود منابع رایگان
          </p>
        </div>
      </div>

      <div className="adm-panel" style={{ marginBlockEnd: 0 }}>
        {telephones.length === 0 ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            هنوز شماره‌ای تأیید نشده است. شماره‌ها پس از ثبت‌نام/ورود پیامکی یا دریافت منابع رایگان، اینجا
            نمایش داده می‌شوند.
          </p>
        ) : (
          <div className="table-scroll">
            <table className="table">
              <thead>
                <tr>
                  <th>شماره موبایل</th>
                  <th>نام</th>
                  <th>منبع</th>
                  <th>اولین تأیید</th>
                  <th>آخرین تأیید</th>
                  <th>دفعات</th>
                </tr>
              </thead>
              <tbody>
                {telephones.map((t) => (
                  <tr key={t.telephone}>
                    <td dir="ltr" style={{ fontFamily: "monospace", fontSize: "0.85rem" }}>
                      {t.telephone}
                    </td>
                    <td>{t.nom || "—"}</td>
                    <td>
                      {t.sources.map((s) => (
                        <span key={s} className="pill" style={{ marginInlineEnd: 4 }}>
                          {s === "login" ? "ورود" : "دانلود"}
                        </span>
                      ))}
                    </td>
                    <td style={{ fontSize: "0.85rem" }}>{dateCourtFa(t.premierAcces)}</td>
                    <td style={{ fontSize: "0.85rem" }}>{dateCourtFa(t.derniereAcces)}</td>
                    <td>
                      <strong>{num(t.verifications)}</strong>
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
