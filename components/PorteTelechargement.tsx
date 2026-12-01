"use client";

/* دروازهٔ OTP برای دانلود منابع رایگان (PDFهای فرمولاسیون).
 *
 * جریان: شمارهٔ موبایل یا ایمیل (یک فیلد) → تشخیص خودکار کانال → کد ۵
 * رقمی (پیامک یا ایمیل) → تأیید → دانلود PDF.
 * مخاطبِ پیامکیِ تأییدشده در پنل مدیریت (بخش «شماره‌های موبایل») ثبت و
 * به دفترچهٔ تلفن ملی پیامک همگام می‌شود (اگر گروه تنظیم شده باشد).
 * این کامپوننت حساب کاربری نمی‌سازد — فقط مخاطب را تأیید و نشست کوتاه
 * دانلود (کوکی otp_dl) را دریافت می‌کند. */

import { useEffect, useState } from "react";

const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

/* `chemin` اجازهٔ استفادهٔ مجدد از همین دروازه برای مسیرهای دانلود دیگر
 * (مثل دانشنامۀ مواد اولیه /knowledge/download) را می‌دهد — مقدار پیش‌فرض
 * رفتار قبلی را دقیقاً حفظ می‌کند. */
export default function PorteTelechargement(props: {
  slug: string;
  libelle?: string;
  intro?: string;
  chemin?: string;
}) {
  const base = props.chemin ?? "/api/free/download";
  const [etape, setEtape] = useState<"tel" | "code" | "ok">("tel");
  const [contact, setContact] = useState("");
  const [code, setCode] = useState("");
  const [renvoiDans, setRenvoiDans] = useState(0);
  const [erreur, setErreur] = useState<string | null>(null);
  const [enCours, setEnCours] = useState(false);

  /* شمارش معکوس ارسال مجدد */
  useEffect(() => {
    if (renvoiDans <= 0) return;
    const t = setTimeout(() => setRenvoiDans((v) => v - 1), 1000);
    return () => clearTimeout(t);
  }, [renvoiDans]);

  /* دانلود خودکار پس از تأیید موفق */
  useEffect(() => {
    if (etape !== "ok") return;
    const t = setTimeout(() => {
      const link = document.createElement("a");
      link.href = `${base}/${encodeURIComponent(props.slug)}`;
      link.download = "";
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }, 400);
    return () => clearTimeout(t);
  }, [etape, props.slug]);

  async function envoyerCode(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    setEnCours(true);
    try {
      const res = await fetch("/api/otp/send", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ contact, but: "download" }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        // سرویس پیامک فعال نیست (خطای پیکربندی سرور) — پیام روشن به کاربر،
        // نه «خطای سرور» ترسناک. علت فنی در لاگ سرور ثبت می‌شود.
        if (data.code === "SMS_NON_CONFIGURE") {
          throw new Error(
            "ارسال کد پیامکی در حال حاضر فعال نیست؛ این مشکل به ورودی شما مربوط نیست. " +
              "لطفاً بعداً دوباره تلاش کنید یا با پشتیبانی تماس بگیرید.",
          );
        }
        throw new Error(data.error || "ارسال کد ممکن نشد؛ دوباره تلاش کنید.");
      }
      setEtape("code");
      setRenvoiDans(typeof data.renvoiApresS === "number" ? data.renvoiApresS : 90);
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
    } finally {
      setEnCours(false);
    }
  }

  async function verifierEtTelecharger(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    setEnCours(true);
    try {
      const res = await fetch("/api/otp/verify", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ contact, code, but: "download" }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "تأیید کد ممکن نشد؛ دوباره تلاش کنید.");
      setEtape("ok");
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
    } finally {
      setEnCours(false);
    }
  }

  if (etape === "ok") {
    return (
      <div className="alert alert--ok" style={{ margin: 0, display: "flex", alignItems: "center", gap: 10, flexWrap: "wrap" }}>
        <span>✓ مخاطب شما تأیید شد — دانلود آغاز می‌شود.</span>
        <a href={`${base}/${encodeURIComponent(props.slug)}`} className="btn btn--primary btn--sm">
          دانلود دوبارهٔ PDF
        </a>
      </div>
    );
  }

  return (
    <div>
      {erreur && (
        <div className="alert alert--ko" role="alert" style={{ marginBottom: 12 }}>
          {erreur}
        </div>
      )}

      {props.intro && (
        <p style={{ margin: "0 0 12px", fontSize: "0.88rem", lineHeight: 1.9 }}>{props.intro}</p>
      )}

      {etape === "tel" ? (
        <form onSubmit={envoyerCode}>
          <label className="field">
            <span>کاربر محترم، شمارهٔ موبایل یا ایمیل خود را وارد کنید</span>
            <input
              dir="ltr"
              required
              inputMode="text"
              value={contact}
              onChange={(e) => setContact(e.target.value)}
              placeholder="09123456789 یا name@example.com"
            />
          </label>
          <button type="submit" className="btn btn--gold btn--block" disabled={enCours}>
            {enCours ? "در حال ارسال کد…" : props.libelle || "دریافت کد و دانلود رایگان"}
          </button>
        </form>
      ) : (
        <div>
          <p style={{ margin: "0 0 12px", fontSize: "0.9rem" }}>
            کد ۵ رقمی به <strong dir="ltr">{contact}</strong> ارسال شد.{" "}
            <button
              type="button"
              style={{ background: "none", border: "none", padding: 0, cursor: "pointer", font: "inherit", textDecoration: "underline", fontWeight: 700 }}
              onClick={() => {
                setEtape("tel");
                setCode("");
                setRenvoiDans(0);
              }}
            >
              ویرایش مخاطب
            </button>
          </p>
          <form onSubmit={verifierEtTelecharger}>
            <label className="field">
              <span>کد تأیید</span>
              <input
                dir="ltr"
                required
                inputMode="numeric"
                autoComplete="one-time-code"
                maxLength={5}
                value={code}
                onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 5))}
                placeholder="۱۲۳۴۵"
                style={{ letterSpacing: 6, textAlign: "center", fontSize: "1.1rem" }}
              />
            </label>
            <button type="submit" className="btn btn--gold btn--block" disabled={enCours}>
              {enCours ? "در حال بررسی…" : "تأیید و دانلود"}
            </button>
          </form>
          <button
            type="button"
            className="btn btn--ghost btn--block"
            style={{ marginTop: 10 }}
            disabled={renvoiDans > 0 || enCours}
            onClick={envoyerCode}
          >
            {renvoiDans > 0 ? `ارسال مجدد کد تا ${fa(renvoiDans)} ثانیه دیگر` : "ارسال مجدد کد"}
          </button>
        </div>
      )}

      <p className="muted" style={{ margin: "10px 0 0", fontSize: "0.78rem" }}>
        با تأیید شماره، فایل PDF رایگان برای شما ارسال می‌شود و شمارهٔ شما برای اطلاع‌رسانی‌های آموزشی ذخیره می‌گردد.
      </p>
    </div>
  );
}
