import Link from "next/link";
import { lireLivres, lireCours } from "@/lib/catalog";
import { statistiques, lireAchats } from "@/lib/purchase";
import { lireJson, num, toman, dateCourtFa } from "@/lib/store";

export const dynamic = "force-dynamic";

export default async function AdminDashboard({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  const params = await searchParams;
  const livres = lireLivres();
  const cours = lireCours();
  const stats = statistiques();
  const achats = lireAchats().slice(0, 6);
  const messages = lireJson<any[]>("messages.json", []).filter((m) => !m.lu);

  return (
    <>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", flexWrap: "wrap", gap: 12, marginBottom: 20 }}>
        <div>
          <h2 style={{ fontFamily: "var(--serif)", fontSize: "1.55rem", margin: 0 }}>نمای کلی</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            وضعیت فروش، کاتالوگ و پیام‌های سایت.
          </p>
        </div>
        <Link href="/books" className="btn btn--ghost btn--sm">
          مشاهده سایت ↗
        </Link>
      </div>

      {params.etat && (
        <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")}>{params.message}</div>
      )}

      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: 14, marginBottom: 24 }}>
        {[
          { t: "کل فروش", v: toman(stats.ca), d: num(stats.nombre) + " سفارش پرداخت‌شده" },
          { t: "فروش کتاب", v: num(stats.livres), d: "نسخه دیجیتال" },
          { t: "ثبت‌نام دوره", v: num(stats.cours), d: "هنرجوی فعال" },
          { t: "کاتالوگ", v: num(livres.length) + " کتاب · " + num(cours.length) + " دوره", d: "عناوین فعال" },
          { t: "پیام‌های جدید", v: num(messages.length), d: "پاسخ‌داده‌نشده" },
        ].map((k) => (
          <div key={k.t} className="admin-stat" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 14, padding: "16px 18px" }}>
            <div style={{ fontSize: "0.78rem", color: "var(--mut)", marginBottom: 6 }}>{k.t}</div>
            <div style={{ fontFamily: "var(--serif)", fontSize: "1.45rem", fontWeight: 800, lineHeight: 1.3 }}>{k.v}</div>
            <div style={{ fontSize: "0.78rem", color: "var(--mut)", marginTop: 6 }}>{k.d}</div>
          </div>
        ))}
      </div>

      <div className="admin-panel" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "20px 22px", marginBottom: 22 }}>
        <h3 style={{ fontFamily: "var(--serif)", fontSize: "1.12rem", margin: "0 0 12px" }}>آخرین سفارش‌ها</h3>
        {achats.length === 0 ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            هنوز سفارشی ثبت نشده است.
          </p>
        ) : (
          <div className="table-scroll"><table className="table">
            <thead>
              <tr>
                <th>شماره</th>
                <th>تاریخ</th>
                <th>محصول</th>
                <th>نوع</th>
                <th>مبلغ</th>
              </tr>
            </thead>
            <tbody>
              {achats.map((a) => (
                <tr key={a.id}>
                  <td style={{ fontFamily: "monospace" }}>{a.ref}</td>
                  <td>{dateCourtFa(a.createdAt)}</td>
                  <td>{a.titre}</td>
                  <td>
                    <span className="pill">{a.type === "book" ? "کتاب" : "دوره"}</span>
                  </td>
                  <td>{toman(a.montant)}</td>
                </tr>
              ))}
            </tbody>
          </table></div>
        )}
      </div>

      <div className="admin-panel" style={{ background: "#fff", border: "1px solid var(--line)", borderRadius: 16, padding: "20px 22px" }}>
        <h3 style={{ fontFamily: "var(--serif)", fontSize: "1.12rem", margin: "0 0 12px" }}>پیام‌های خوانده‌نشده</h3>
        {messages.length === 0 ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            صندوق پیام‌ها خالی است.
          </p>
        ) : (
          <ul style={{ margin: 0, padding: 0, listStyle: "none" }}>
            {messages.slice(0, 5).map((m) => (
              <li key={m.id} style={{ padding: "10px 0", borderBottom: "1px solid var(--line)", fontSize: "0.9rem" }}>
                <strong>{m.name}</strong> — {m.sujet}
                <div className="muted" style={{ fontSize: "0.82rem" }}>{m.texte.slice(0, 90)}…</div>
              </li>
            ))}
          </ul>
        )}
        <Link href="/admin/orders" className="btn btn--ghost btn--sm" style={{ marginTop: 12 }}>
          مدیریت سفارش‌ها و پیام‌ها ←
        </Link>
      </div>
    </>
  );
}
