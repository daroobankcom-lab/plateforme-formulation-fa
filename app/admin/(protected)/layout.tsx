import Link from "next/link";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { verifierJetonAdmin, NOM_COOKIE_ADMIN } from "@/lib/auth";
import { deconnexionAdmin } from "../actions";

export const dynamic = "force-dynamic";

export const metadata = {
  robots: { index: false, follow: false },
};

const SECTIONS = [
  { href: "/admin", label: "نمای کلی" },
  { href: "/admin/books", label: "کتاب‌ها و کتابخانه" },
  { href: "/admin/distribution", label: "مقالات و انتشار چندکاناله" },
  { href: "/admin/orders", label: "سفارش‌ها و پیام‌ها" },
  { href: "/admin/users", label: "کاربران" },
];

export default async function LayoutAdmin({ children }: { children: React.ReactNode }) {
  const jar = await cookies();
  const utilisateur = verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  if (!utilisateur) redirect("/admin/login");

  return (
    <div style={{ display: "grid", gridTemplateColumns: "250px 1fr", minHeight: "100vh", background: "#f1eee7" }} className="adm-grille">
      <aside style={{ background: "#12241e", color: "#e9e4d8", padding: "26px 20px 34px", position: "sticky", top: 0, alignSelf: "start" }}>
        <h1 style={{ color: "var(--white)", fontSize: "1.15rem", marginBottom: 2 }}>کاسمتیک‌پرو</h1>
        <div style={{ fontSize: "0.74rem", letterSpacing: "0.1em", color: "var(--sage)", marginBottom: 22 }}>
          پنل مدیریت
        </div>
        <nav style={{ display: "grid", gap: 4, marginBottom: 22 }}>
          {SECTIONS.map((s) => (
            <Link
              key={s.href}
              href={s.href}
              style={{
                display: "block",
                padding: "10px 12px",
                borderRadius: 10,
                color: "var(--sage-l)",
                fontWeight: 700,
                fontSize: "0.92rem",
              }}
            >
              {s.label}
            </Link>
          ))}
        </nav>
        <div style={{ fontSize: "0.78rem", color: "var(--sage)", lineHeight: 1.9, borderTop: "1px solid rgba(255,255,255,0.14)", paddingTop: 14 }}>
          واردشده به‌عنوان <strong style={{ color: "var(--white)" }}>{utilisateur}</strong>
        </div>
        <form action={deconnexionAdmin} style={{ marginTop: 14 }}>
          <button
            type="submit"
            style={{
              width: "100%",
              padding: "10px 14px",
              borderRadius: 999,
              border: "1px solid rgba(255,255,255,0.3)",
              background: "transparent",
              color: "var(--sage-l)",
              fontWeight: 700,
              cursor: "pointer",
            }}
          >
            خروج
          </button>
        </form>
        <div style={{ marginTop: 16, fontSize: "0.82rem" }}>
          <Link href="/" style={{ color: "var(--sage)" }}>
            ← بازگشت به سایت
          </Link>
        </div>
      </aside>
      <main style={{ padding: "28px 32px 60px" }}>{children}</main>

      <style>{`@media (max-width: 860px){.adm-grille{grid-template-columns:1fr !important}}`}</style>
    </div>
  );
}
