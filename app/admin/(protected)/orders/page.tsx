import { marquerMessageLu } from "../../actions";
import { lireAchats, statistiques } from "@/lib/purchase";
import { lireJson, num, toman, dateCourtFa, dateFa } from "@/lib/store";

export const dynamic = "force-dynamic";

type Message = {
  id: string;
  name: string;
  email: string;
  sujet: string;
  texte: string;
  createdAt: string;
  lu: boolean;
};

export default async function AdminOrdersPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  const params = await searchParams;
  const achats = lireAchats().sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
  const messages = lireJson<Message[]>("messages.json", []).sort((a, b) =>
    a.createdAt < b.createdAt ? 1 : -1
  );
  const stats = statistiques();

  return (
    <>
      <div style={{ marginBottom: 20 }}>
        <h2 style={{ fontFamily: "var(--serif)", fontSize: "1.55rem", margin: 0 }}>سفارش‌ها و پیام‌ها</h2>
        <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
          هر سفارش، دسترسی مشتری به محصول را باز می‌کند. سوابق این صفحه برای پشتیبانی و حسابداری است.
        </p>
      </div>

      {params.etat && (
        <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")}>{params.message}</div>
      )}

      <div className="admin-panel" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "22px 24px", marginBottom: 22 }}>
        <h3 style={{ fontFamily: "var(--serif)", fontSize: "1.12rem", margin: "0 0 14px" }}>
          سفارش‌ها ({num(achats.length)})
        </h3>
        {achats.length === 0 ? (
          <p className="muted">هنوز سفارشی ثبت نشده است.</p>
        ) : (
          <div style={{ overflowX: "auto", maxHeight: 460, overflowY: "auto" }}>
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
                    <td style={{ fontFamily: "monospace" }}>{a.ref}</td>
                    <td>{dateCourtFa(a.createdAt)}</td>
                    <td dir="ltr" style={{ textAlign: "right" }}>{a.email}</td>
                    <td>{a.titre}</td>
                    <td>
                      <span className="pill">{a.type === "book" ? "کتاب" : "دوره"}</span>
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

      <div className="admin-panel" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "22px 24px" }}>
        <h3 style={{ fontFamily: "var(--serif)", fontSize: "1.12rem", margin: "0 0 14px" }}>
          پیام‌های تماس ({num(messages.length)})
        </h3>
        {messages.length === 0 ? (
          <p className="muted">پیامی دریافت نشده است.</p>
        ) : (
          <div style={{ display: "grid", gap: 12 }}>
            {messages.map((m) => (
              <div
                key={m.id}
                style={{
                  border: "1px solid var(--line)",
                  borderRadius: 12,
                  padding: "16px 18px",
                  background: m.lu ? "var(--paper)" : "var(--brass-l)",
                }}
              >
                <div style={{ display: "flex", justifyContent: "space-between", flexWrap: "wrap", gap: 10, marginBottom: 6 }}>
                  <strong>
                    {m.name} <span className="muted" dir="ltr">({m.email})</span>
                  </strong>
                  <span className="meta">{dateFa(m.createdAt)}</span>
                </div>
                <div style={{ fontWeight: 700, marginBottom: 6 }}>{m.sujet}</div>
                <p style={{ margin: "0 0 10px", lineHeight: 2, fontSize: "0.93rem" }}>{m.texte}</p>
                {!m.lu && (
                  <form action={marquerMessageLu}>
                    <input type="hidden" name="id" value={m.id} />
                    <button className="btn btn--ghost btn--sm" type="submit">
                      علامت‌گذاری به‌عنوان خوانده‌شده
                    </button>
                  </form>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  );
}
