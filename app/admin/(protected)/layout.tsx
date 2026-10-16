import Link from "next/link";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { verifierJetonAdmin, NOM_COOKIE_ADMIN } from "@/lib/auth";
import { deconnexionAdmin } from "../actions";

export const dynamic = "force-dynamic";

const sections = [
  { href: "/admin", label: "نمای کلی" },
  { href: "/admin/books", label: "کتاب‌ها و کتابخانه" },
  { href: "/admin/distribution", label: "مقالات و انتشار" },
  { href: "/admin/orders", label: "سفارش‌ها و پیام‌ها" },
  { href: "/admin/users", label: "کاربران" },
];

export default async function LayoutAdmin({ children }: { children: React.ReactNode }) {
  const jar = await cookies();
  const user = verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  if (!user) redirect("/admin/login");

  return (
    <div className="adm-grille">
      <aside className="adm-sidebar">
        <span className="eyebrow">فضای مدیریت / کاسمتیک‌پرو</span>
        <h1>مرکز مدیریت</h1>
        <nav aria-label="بخش‌های مدیریت">{sections.map((section) => <Link key={section.href} href={section.href}>{section.label}</Link>)}</nav>
        <div className="adm-sidebar__account">واردشده به‌عنوان <strong>{user}</strong></div>
        <form action={deconnexionAdmin}><button type="submit" className="btn btn--outline-light btn--block">خروج از مدیریت</button></form>
        <Link href="/" className="adm-sidebar__back">← بازگشت به سایت</Link>
      </aside>
      <main className="adm-content">{children}</main>
    </div>
  );
}
