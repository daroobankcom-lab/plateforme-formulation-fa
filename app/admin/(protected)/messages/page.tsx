import Link from "next/link";
import { lireMessages } from "@/lib/messages";
import { num } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";
import { marquerMessageLu } from "@/app/admin/actions";
import BoutonSupprimerMessage from "@/components/BoutonSupprimerMessage";
import type { MessageContact } from "@/lib/contact-info";

export const dynamic = "force-dynamic";

export const metadata = {
  robots: { index: false, follow: false },
};

/** Date + heure en persan, pour trier et situer chaque message. */
function quandFa(iso: string): string {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium", timeStyle: "short" }).format(d);
}

/** `09123456789` → `+989123456789` (lien tel: universel). */
function telInternational(phone: string): string {
  const chiffres = phone.replace(/\D/g, "");
  if (!chiffres) return "";
  return "+98" + chiffres.replace(/^0/, "");
}

export default async function AdminMessagesPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string; vu?: string; q?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;

  const tous = (await lireMessages()).sort((a, b) =>
    a.createdAt < b.createdAt ? 1 : -1
  );
  const nonLus = tous.filter((m) => !m.lu).length;

  const q = (params.q || "").trim().toLocaleLowerCase("fa");
  const seulementNonLus = params.vu === "non";

  const filtres = tous.filter((m) => {
    if (seulementNonLus && m.lu) return false;
    if (!q) return true;
    return [m.name, m.email, m.sujet, m.texte, m.phone]
      .join(" ")
      .toLocaleLowerCase("fa")
      .includes(q);
  });

  /* Garde-fou d'affichage : la boîte reste fluide même après des centaines
     de messages. Les plus récents sont en tête. */
  const LIMITE = 120;
  const visibles = filtres.slice(0, LIMITE);

  const lienFiltre = (vu: "tous" | "non") => {
    const p = new URLSearchParams();
    if (vu === "non") p.set("vu", "non");
    if (q) p.set("q", params.q || "");
    const s = p.toString();
    return "/admin/messages" + (s ? "?" + s : "");
  };

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>پیام‌های تماس</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            هر پیامی که از فرم صفحهٔ «تماس با ما» ارسال شود، اینجا ثبت می‌شود.
          </p>
        </div>
        <Link href="/contact" className="btn btn--ghost btn--sm">
          مشاهدهٔ فرم تماس ↗
        </Link>
      </div>

      {params.etat && (
        <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")}>
          {params.message}
        </div>
      )}

      <div className="adm-msg-barre">
        <div className="adm-msg-filtres" role="group" aria-label="فیلتر پیام‌ها">
          <Link
            href={lienFiltre("tous")}
            className={"adm-chip" + (!seulementNonLus ? " is-active" : "")}
            aria-current={!seulementNonLus ? "page" : undefined}
          >
            همه ({num(tous.length)})
          </Link>
          <Link
            href={lienFiltre("non")}
            className={"adm-chip" + (seulementNonLus ? " is-active" : "")}
            aria-current={seulementNonLus ? "page" : undefined}
          >
            خوانده‌نشده ({num(nonLus)})
          </Link>
        </div>

        <form action="/admin/messages" method="get" className="adm-msg-recherche" role="search">
          {seulementNonLus && <input type="hidden" name="vu" value="non" />}
          <label htmlFor="adm-msg-q" className="adm-visually-hidden">
            جست‌وجو در پیام‌ها
          </label>
          <input
            id="adm-msg-q"
            type="search"
            name="q"
            defaultValue={params.q || ""}
            placeholder="نام، ایمیل، موضوع یا متن پیام…"
          />
          <button className="btn btn--ghost btn--sm" type="submit">
            جست‌وجو
          </button>
        </form>
      </div>

      {visibles.length === 0 ? (
        <div className="adm-panel">
          <p className="muted" style={{ margin: 0 }}>
            {tous.length === 0
              ? "هنوز پیامی از فرم تماس دریافت نشده است."
              : "پیامی با این فیلتر پیدا نشد."}
          </p>
        </div>
      ) : (
        <div className="adm-msg-liste">
          {visibles.map((m) => (
            <article key={m.id} className={"adm-msg" + (m.lu ? "" : " adm-msg--non-lu")}>
              <header className="adm-msg__tete">
                <div className="adm-msg__identite">
                  <strong>{m.name}</strong>
                  {!m.lu && <span className="adm-msg__pastille">جدید</span>}
                  <div className="adm-msg__coords">
                    <a href={`mailto:${m.email}`} dir="ltr">
                      {m.email}
                    </a>
                    {m.phone ? (
                      <a href={`tel:${telInternational(m.phone)}`} dir="ltr">
                        {m.phone}
                      </a>
                    ) : (
                      <span className="muted">بدون شمارهٔ تماس</span>
                    )}
                  </div>
                </div>
                <time className="adm-msg__date" dateTime={m.createdAt}>
                  {quandFa(m.createdAt)}
                </time>
              </header>

              <h3 className="adm-msg__sujet">{m.sujet || "(بدون موضوع)"}</h3>
              <p className="adm-msg__texte">{m.texte}</p>

              <div className="adm-msg__actions">
                <form action={marquerMessageLu}>
                  <input type="hidden" name="id" value={m.id} />
                  <input type="hidden" name="lu" value={m.lu ? "0" : "1"} />
                  <button className="btn btn--ghost btn--sm" type="submit">
                    {m.lu ? "بازگردانی به خوانده‌نشده" : "علامت‌گذاری به‌عنوان خوانده‌شده"}
                  </button>
                </form>
                <BoutonSupprimerMessage id={m.id} nom={m.name} />
              </div>
            </article>
          ))}
        </div>
      )}

      {filtres.length > LIMITE && (
        <p className="muted" style={{ fontSize: "0.85rem", marginBlockStart: 14 }}>
          {num(LIMITE)} پیام آخر از {num(filtres.length)} پیام نمایش داده شده است؛ برای رسیدن به
          پیام‌های قدیمی‌تر از جست‌وجو استفاده کنید.
        </p>
      )}
    </>
  );
}
