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
  { href: "/admin/videos", label: "ویدیوهای دوره‌ها" },
  { href: "/admin/distribution", label: "مقالات و انتشار چندکاناله" },
  { href: "/admin/orders", label: "سفارش‌ها و پیام‌ها" },
  { href: "/admin/users", label: "کاربران" },
];

/* Refonte v2 : la logique d'authentification (cookie + verifierJetonAdmin +
   deconnexionAdmin) est intacte ; seules les classes changent — le style
   vit dans globals.css (.adm-*). */
export default async function LayoutAdmin({ children }: { children: React.ReactNode }) {
  const jar = await cookies();
  const utilisateur = verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  if (!utilisateur) redirect("/admin/login");

  return (
    <div className="adm-grille">
      <aside className="adm-sidebar">
        <div className="adm-brand">
          <span className="brand__mark" aria-hidden="true">ک</span>
          <strong>کاسمتیک‌پرو</strong>
        </div>
        <div className="adm-kicker">پنل مدیریت</div>
        <nav className="adm-nav" aria-label="ناوبری مدیریت">
          {SECTIONS.map((s) => (
            <Link key={s.href} href={s.href} className="adm-link">
              {s.label}
            </Link>
          ))}
        </nav>
        <div className="adm-meta">
          واردشده به‌عنوان <strong>{utilisateur}</strong>
        </div>
        <form action={deconnexionAdmin} className="adm-logout-wrap">
          <button type="submit" className="adm-logout">
            خروج
          </button>
        </form>
        <div style={{ marginTop: 16, fontSize: "0.82rem" }}>
          <Link href="/" className="adm-back">
            ← بازگشت به سایت
          </Link>
        </div>
      </aside>
      <main className="adm-main">{children}</main>
    </div>
  );
}
