import Link from "next/link";
import { exigerAdminPage } from "@/lib/admin-page";
import { boiteConfiguree, listerBoite, lireMessage, type CourielComplet } from "@/lib/boite-reception";
import { num } from "@/lib/store";

export const dynamic = "force-dynamic";

export const metadata = {
  robots: { index: false, follow: false },
};

/**
 * پنل مدیریت ← «دریافت ایمیل» — صندوق ورودی حساب ایمیل سایت (EMAIL_USER).
 *
 * خواندن مستقیم با IMAP فقط-خواندنی از میل‌سرور خودمان (lib/boite-reception):
 * بدون هیچ کلاینت ایمیل جداگانه، بدون API عمومی و بدون ذخیره‌سازی پیام‌ها.
 * نمایش کامل یک پیام با ?uid=… و صفحه‌بندی فهرست با ?page=… .
 */

const LIMITE = 20;

/** تاریخ/ساعت فارسی خوانا. */
function quandFa(d: Date | null): string {
  if (!d || Number.isNaN(d.getTime())) return "—";
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium", timeStyle: "short" }).format(d);
}

/** حجم خوانا (بایت/کیلوبایت). */
function tailleFa(octets: number): string {
  if (!octets) return "—";
  if (octets < 1024) return `${num(octets)} بایت`;
  if (octets < 1024 * 1024) return `${num(Math.round(octets / 1024))} کیلوبایت`;
  return `${num(Math.round(octets / (1024 * 1024)))} مگابایت`;
}

/** نمایش کامل یک پیام (?uid=…) — سربرگ + کدهای عددی + متن. */
function VueMessage({ m }: { m: CourielComplet }) {
  return (
    <article className="adm-panel" style={{ padding: 20 }}>
      <h3 style={{ margin: "0 0 10px", fontSize: "1.15rem", lineHeight: 1.8 }}>{m.sujet}</h3>
      <div className="adm-msg__coords" style={{ display: "grid", gap: 4, margin: "0 0 14px", fontSize: "0.88rem" }}>
        <span>
          <strong>از:</strong>{" "}
          {m.expediteur ? (
            <span dir="auto">{m.expediteur}</span>
          ) : (
            <span className="muted">نامشخص</span>
          )}
        </span>
        <span>
          <strong>به:</strong>{" "}
          {m.destinataires ? <span dir="auto">{m.destinataires}</span> : <span className="muted">—</span>}
        </span>
        <span>
          <strong>زمان:</strong> {quandFa(m.date)} · <strong>حجم:</strong> {tailleFa(m.taille)}
        </span>
      </div>

      {m.codes.length > 0 && (
        <div
          style={{
            margin: "0 0 16px",
            padding: "10px 14px",
            background: "rgba(44, 110, 99, 0.08)",
            border: "1px solid rgba(44, 110, 99, 0.25)",
            borderRadius: 10,
            fontSize: "0.9rem",
          }}
        >
          کدهای عددی این پیام (کد تأیید/OTP):{" "}
          {m.codes.map((c) => (
            <span key={c} className="badge badge--pine" dir="ltr" style={{ marginInlineStart: 6, fontSize: "0.95rem", fontWeight: 800 }}>
              {c}
            </span>
          ))}
        </div>
      )}

      <div
        dir="auto"
        style={{
          whiteSpace: "pre-wrap",
          wordBreak: "break-word",
          lineHeight: 2,
          fontSize: "0.94rem",
          maxHeight: "60vh",
          overflowY: "auto",
          padding: "14px 16px",
          background: "rgba(0, 0, 0, 0.03)",
          borderRadius: 10,
        }}
      >
        {m.texte || "— این پیام متن ساده ندارد —"}
      </div>
    </article>
  );
}

export default async function AdminBoiteReceptionPage({
  searchParams,
}: {
  searchParams: Promise<{ page?: string; uid?: string }>;
}) {
  await exigerAdminPage();
  const params = await searchParams;

  /* ─── حالت ۱ : نمایش کامل یک پیام ─── */
  const uidDemande = Number(params.uid);
  if (Number.isInteger(uidDemande) && uidDemande > 0) {
    let message: CourielComplet | null = null;
    let erreur = "";
    try {
      message = await lireMessage(uidDemande);
    } catch (e) {
      erreur = e instanceof Error ? e.message : String(e);
    }
    return (
      <>
        <div className="adm-head">
          <div>
            <h2>دریافت ایمیل — پیام</h2>
            <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
              نمایش کامل یک پیام از صندوق ورودی (فقط-خواندنی).
            </p>
          </div>
          <Link href="/admin/boite-reception" className="btn btn--ghost btn--sm">
            → بازگشت به صندوق
          </Link>
        </div>

        {erreur ? (
          <div className="alert alert--ko">{erreur}</div>
        ) : message ? (
          <VueMessage m={message} />
        ) : (
          <div className="adm-panel">
            <p className="muted" style={{ margin: 0 }}>
              پیامی با این شناسه در صندوق پیدا نشد — ممکن است در میل‌سرور حذف شده باشد.
            </p>
          </div>
        )}
      </>
    );
  }

  /* ─── حالت ۲ : فهرست صندوق ─── */
  if (!boiteConfiguree()) {
    return (
      <>
        <div className="adm-head">
          <div>
            <h2>دریافت ایمیل</h2>
            <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
              صندوق ورودی حساب ایمیل سایت، مستقیم از میل‌سرور.
            </p>
          </div>
        </div>
        <div className="adm-panel">
          <p style={{ margin: 0, lineHeight: 2 }}>
            ایمیل سایت هنوز پیکربندی نشده است. برای فعال‌شدن صندوق، این سه مقدار را در
            <code> .env</code> سرور تنظیم کنید (همان مقادیر ارسال ایمیل):{" "}
            <code>EMAIL_HOST</code> ، <code>EMAIL_USER</code> ، <code>EMAIL_PASS</code> — و سپس کانتینر اپ را
            ری‌استارت کنید.
          </p>
        </div>
      </>
    );
  }

  const page = Math.max(1, Number(params.page) || 1);
  let messages: Awaited<ReturnType<typeof listerBoite>>["messages"] = [];
  let total = 0;
  let erreur = "";
  try {
    ({ messages, total } = await listerBoite(page, LIMITE));
  } catch (e) {
    erreur = e instanceof Error ? e.message : String(e);
  }

  const pageSuivante = page * LIMITE < total;
  const pagePrecedente = page > 1;

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>دریافت ایمیل</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            صندوق ورودی حساب ایمیل سایت — {total > 0 ? `${num(total)} پیام` : "خالی"} · نمایش فقط-خواندنی (وضعیت
            خوانده‌شده/خوانده‌نشدهٔ میل‌سرور تغییر نمی‌کند)
          </p>
        </div>
        <Link href="/admin/boite-reception" className="btn btn--ghost btn--sm">
          ↻ تازه‌سازی
        </Link>
      </div>

      {erreur ? (
        <div className="alert alert--ko">{erreur}</div>
      ) : messages.length === 0 ? (
        <div className="adm-panel">
          <p className="muted" style={{ margin: 0 }}>
            {total === 0
              ? "هنوز پیامی در صندوق دریافت نشده است."
              : "صفحهٔ خالی — به آخرین فهرست برگردید."}
          </p>
        </div>
      ) : (
        <div className="adm-msg-liste">
          {messages.map((m) => (
            <Link
              key={m.uid}
              href={`/admin/boite-reception?uid=${m.uid}`}
              className={"adm-msg" + (m.nonLu ? " adm-msg--non-lu" : "")}
              style={{ display: "block", color: "inherit", textDecoration: "none" }}
            >
              <header className="adm-msg__tete">
                <div className="adm-msg__identite">
                  <strong>{m.expediteur || "فرستندهٔ نامشخص"}</strong>
                  {m.nonLu && <span className="adm-msg__pastille">جدید</span>}
                  <div className="adm-msg__coords">
                    <span dir="auto">{m.expediteur}</span>
                  </div>
                </div>
                <time className="adm-msg__date" dateTime={m.date?.toISOString?.() || undefined}>
                  {quandFa(m.date)}
                </time>
              </header>
              <h3 className="adm-msg__sujet" dir="auto">
                {m.sujet}
              </h3>
              <p className="adm-msg__texte" dir="auto">
                {m.extrait || `(${tailleFa(m.taille)})`}
              </p>
            </Link>
          ))}
        </div>
      )}

      {(pagePrecedente || pageSuivante) && (
        <div style={{ display: "flex", gap: 10, marginTop: 18 }}>
          {pagePrecedente && (
            <Link href={`/admin/boite-reception?page=${page - 1}`} className="btn btn--ghost btn--sm">
              → جدیدترها
            </Link>
          )}
          {pageSuivante && (
            <Link href={`/admin/boite-reception?page=${page + 1}`} className="btn btn--ghost btn--sm">
              قدیمی‌ترها ←
            </Link>
          )}
        </div>
      )}
    </>
  );
}
