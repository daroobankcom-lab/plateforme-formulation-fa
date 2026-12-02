import Link from "next/link";
import { cookies } from "next/headers";
import { notFound } from "next/navigation";
import { verifierJetonAdmin, NOM_COOKIE_ADMIN } from "@/lib/auth";
import { compterNonLus } from "@/lib/messages";
import { num } from "@/lib/store";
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
  { href: "/admin/orders", label: "سفارش‌ها" },
  { href: "/admin/messages", label: "پیام‌های تماس" },
  { href: "/admin/emails", label: "ارسال ایمیل" },
  { href: "/admin/boite-reception", label: "دریافت ایمیل" },
  { href: "/admin/users", label: "کاربران" },
  { href: "/admin/phones", label: "شماره‌های موبایل" },
  { href: "/admin/encyclopedie", label: "دانشنامۀ تخصصی" },
];

/* Refonte v2 : la logique d'authentification (cookie + verifierJetonAdmin +
   deconnexionAdmin) est intacte ; seules les classes changent — le style
   vit dans globals.css (.adm-*). */
export default async function LayoutAdmin({ children }: { children: React.ReactNode }) {
  const jar = await cookies();
  const utilisateur = verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  // 404 sans session : ne jamais révéler l'existence ni l'URL de connexion.
  if (!utilisateur) notFound();

  /* Nombre de messages non lus : affiché en pastille dans le menu, pour que
     la boîte de réception ne passe pas inaperçue. */
  const nonLus = await compterNonLus();

  return (
    <div className="adm-grille">
      <aside className="adm-sidebar">
        <div className="adm-brand">
          <span className="brand__mark" aria-hidden="true">ک</span>
          <strong>زیبولوژی</strong>
        </div>
        <div className="adm-kicker">پنل مدیریت</div>
        <nav className="adm-nav" aria-label="ناوبری مدیریت">
          {SECTIONS.map((s) => (
            <Link key={s.href} href={s.href} className="adm-link">
              {s.label}
              {s.href === "/admin/messages" && nonLus > 0 && (
                <span className="adm-badge" aria-label={`${nonLus} پیام خوانده‌نشده`}>
                  {num(nonLus)}
                </span>
              )}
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
