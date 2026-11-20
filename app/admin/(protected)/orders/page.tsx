import { lireAchats, statistiques } from "@/lib/purchase";
import { num, toman, dateCourtFa } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";

export const dynamic = "force-dynamic";

export default async function AdminOrdersPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;
  const achats = (await lireAchats()).sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
  const stats = await statistiques();

  return (
    <>
      <div className="adm-head" style={{ marginBottom: 20 }}>
        <h2>سفارش‌ها و پیام‌ها</h2>
        <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
          هر سفارش، دسترسی مشتری به محصول را باز می‌کند. سوابق این صفحه برای پشتیبانی و حسابداری است.
        </p>
      </div>

      {params.etat && (
        <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")}>{params.message}</div>
      )}

      <div className="adm-panel">
        <h3>
          سفارش‌ها ({num(achats.length)})
        </h3>
        {achats.length === 0 ? (
          <p className="muted">هنوز سفارشی ثبت نشده است.</p>
        ) : (
          <div className="table-scroll-460">
            <table className="table">
              <thead>
                <tr>
                  <th>شماره سفارش</th>
                  <th>تاریخ</th>
                  <th>مشتری</th>
                  <th>محصول</th>
                  <th>نوع</th>
                  <th>مبلغ</th>
                  <th>وضعیت</th>
                </tr>
              </thead>
              <tbody>
                {achats.map((a) => (
                  <tr key={a.id}>
                    <td className="ref" dir="ltr">{a.ref}</td>
                    <td>{dateCourtFa(a.createdAt)}</td>
                    <td dir="ltr" style={{ textAlign: "right" }}>{a.email}</td>
                    <td>{a.titre}</td>
                    <td>
                      <span className="pill">{a.type === "book" ? "کتاب" : a.type === "formation" ? "دورهٔ آنلاین" : "دوره"}</span>
                    </td>
                    <td>{toman(a.montant)}</td>
                    <td>
                      {a.statut === "paye" ? (
                        <span className="pill pill--ok">پرداخت‌شده</span>
                      ) : (
                        <span className="pill pill--wait">{a.statut}</span>
                      )}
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
