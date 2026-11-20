import Link from "next/link";
import { lireLivres, lireCours } from "@/lib/catalog";
import { statistiques, lireAchats } from "@/lib/purchase";
import { lireMessages } from "@/lib/messages";
import { num, toman, dateCourtFa } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";

export const dynamic = "force-dynamic";

export default async function AdminDashboard({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;
  const livres = lireLivres();
  const cours = lireCours();
  const stats = await statistiques();
  const achats = (await lireAchats()).slice(0, 6);
  const messages = (await lireMessages()).filter((m) => !m.lu);

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>نمای کلی</h2>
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

      <div className="kpi-grid">
        {[
          { t: "کل فروش", v: toman(stats.ca), d: num(stats.nombre) + " سفارش پرداخت‌شده" },
          { t: "فروش کتاب", v: num(stats.livres), d: "نسخه دیجیتال" },
          { t: "ثبت‌نام دوره", v: num(stats.cours), d: "هنرجوی فعال" },
          { t: "کاتالوگ", v: num(livres.length) + " کتاب · " + num(cours.length) + " دوره", d: "عناوین فعال" },
          {
            t: "پیام‌های جدید",
            v: num(messages.length),
            d: "پاسخ‌داده‌نشده — مشاهدهٔ صندوق",
            href: "/admin/messages",
          },
        ].map((k) =>
          k.href ? (
            <Link key={k.t} href={k.href} className="kpi kpi--lien">
              <span className="kpi-t">{k.t}</span>
              <strong>{k.v}</strong>
              <span className="kpi-d">{k.d}</span>
            </Link>
          ) : (
            <div key={k.t} className="kpi">
              <div className="kpi-t">{k.t}</div>
              <strong>{k.v}</strong>
              <div className="kpi-d">{k.d}</div>
            </div>
          )
        )}
      </div>

      <div className="adm-panel">
        <h3>آخرین سفارش‌ها</h3>
        {achats.length === 0 ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            هنوز سفارشی ثبت نشده است.
          </p>
        ) : (
          <table className="table">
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
                  <td className="ref" dir="ltr">{a.ref}</td>
                  <td>{dateCourtFa(a.createdAt)}</td>
                  <td>{a.titre}</td>
                  <td>
                    <span className="pill">{a.type === "book" ? "کتاب" : a.type === "formation" ? "دورهٔ آنلاین" : "دوره"}</span>
                  </td>
                  <td>{toman(a.montant)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>

      <div className="adm-panel" style={{ marginBlockEnd: 0 }}>
        <h3>پیام‌های خوانده‌نشده</h3>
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
