"use client";

/* پنجرهٔ ورود/ثبت‌نام (مودال) با کد پیامکی — بدون ترک صفحه.
 *
 * فیلدها: شمارهٔ موبایل (الزامی)، نام و نام خانوادگی (الزامی — برای صدور
 * گواهینامهٔ دوره‌ها)، ایمیل (اختیاری). هر فیلد آیکون خود را دارد.
 * جریان: فرم → ارسال کد (/api/otp/send با but="login") → وارد کردن کد →
 * تأیید (/api/auth/otp) → هدایت خودکار به حساب کاربری (/account).
 *
 * دسترس‌پذیری: role="dialog" + aria-modal، بستن با Esc یا کلیک روی پس‌زمینه،
 * قفل اسکرول بدنه هنگام باز بودن. */

import { useEffect, useState } from "react";
import Icon from "./Icon";

const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

const styleLibelle: React.CSSProperties = {
  display: "inline-flex",
  alignItems: "center",
  gap: 7,
};

export default function ModaleConnexion(props: { ouvert: boolean; onFermer: () => void }) {
  const [etape, setEtape] = useState<"formulaire" | "code">("formulaire");
  const [telephone, setTelephone] = useState("");
  const [nom, setNom] = useState("");
  const [email, setEmail] = useState("");
  const [code, setCode] = useState("");
  const [renvoiDans, setRenvoiDans] = useState(0);
  const [erreur, setErreur] = useState<string | null>(null);
  const [enCours, setEnCours] = useState(false);

  /* Esc = بستن؛ قفل اسکرول بدنه هنگام باز بودن پنجره */
  useEffect(() => {
    if (!props.ouvert) return;
    const surTouche = (e: KeyboardEvent) => {
      if (e.key === "Escape") props.onFermer();
    };
    window.addEventListener("keydown", surTouche);
    const debitAvant = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", surTouche);
      document.body.style.overflow = debitAvant;
    };
  }, [props.ouvert, props.onFermer]);

  /* ریست کامل هنگام بستن */
  useEffect(() => {
    if (props.ouvert) return;
    setEtape("formulaire");
    setCode("");
    setRenvoiDans(0);
    setErreur(null);
    setEnCours(false);
  }, [props.ouvert]);

  /* شمارش معکوس ارسال مجدد کد */
  useEffect(() => {
    if (renvoiDans <= 0) return;
    const t = setTimeout(() => setRenvoiDans((v) => v - 1), 1000);
    return () => clearTimeout(t);
  }, [renvoiDans]);

  if (!props.ouvert) return null;

  async function envoyerCode(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    setEnCours(true);
    try {
      const res = await fetch("/api/otp/send", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ telephone, but: "login" }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "ارسال کد ممکن نشد؛ دوباره تلاش کنید.");
      setEtape("code");
      setRenvoiDans(typeof data.renvoiApresS === "number" ? data.renvoiApresS : 90);
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
    } finally {
      setEnCours(false);
    }
  }

  async function verifierEtEntrer(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    setEnCours(true);
    try {
      const res = await fetch("/api/auth/otp", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ telephone, code, nom, email }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "ورود ناموفق بود.");
      /* اتصال موفق → هدایت مستقیم به فضای شخصی کاربر */
      window.location.href = "/account";
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  return (
    <div
      className="otp-modal-backdrop"
      onClick={props.onFermer}
      role="presentation"
    >
      <div
        className="otp-modal"
        role="dialog"
        aria-modal="true"
        aria-labelledby="otp-modal-titre"
        onClick={(e) => e.stopPropagation()}
      >
        <button type="button" className="otp-modal__close" onClick={props.onFermer} aria-label="بستن">
          <Icon name="close" size={18} />
        </button>

        <h2 id="otp-modal-titre" style={{ margin: "0 0 6px", fontSize: "1.25rem" }}>
          ورود یا ثبت‌نام
        </h2>
        <p className="muted" style={{ margin: "0 0 18px", fontSize: "0.88rem" }}>
          {etape === "formulaire"
            ? "با شمارهٔ موبایل خود وارد شوید — حساب ندارید؟ همین‌جا ساخته می‌شود."
            : `کد ۶ رقمی ارسال‌شده به ${telephone} را وارد کنید.`}
        </p>

        {erreur && (
          <div className="alert alert--ko" role="alert" style={{ marginBottom: 14 }}>
            {erreur}
          </div>
        )}

        {etape === "formulaire" ? (
          <form onSubmit={envoyerCode}>
            <label className="field">
              <span style={styleLibelle}>
                <Icon name="phone" size={16} />
                شمارهٔ موبایل <strong style={{ color: "var(--clay-500)" }}>(الزامی)</strong>
              </span>
              <input
                dir="ltr"
                required
                inputMode="tel"
                autoComplete="tel"
                value={telephone}
                onChange={(e) => setTelephone(e.target.value)}
                placeholder="09123456789"
              />
            </label>

            <label className="field">
              <span style={styleLibelle}>
                <Icon name="user" size={16} />
                نام و نام خانوادگی <strong style={{ color: "var(--clay-500)" }}>(الزامی)</strong>
              </span>
              <input
                required
                autoComplete="name"
                value={nom}
                onChange={(e) => setNom(e.target.value)}
                placeholder="مثال: سارا محمدی"
              />
              <small className="muted" style={{ display: "block", marginBlockStart: 5, fontSize: "0.76rem" }}>
                این نام روی گواهینامهٔ دوره‌های شما درج می‌شود.
              </small>
            </label>

            <label className="field">
              <span style={styleLibelle}>
                <Icon name="mail" size={16} />
                ایمیل <span className="muted">(اختیاری)</span>
              </span>
              <input
                type="email"
                dir="ltr"
                autoComplete="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
              />
            </label>

            <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
              {enCours ? "در حال ارسال کد…" : "دریافت کد تأیید"}
            </button>
          </form>
        ) : (
          <div>
            <form onSubmit={verifierEtEntrer}>
              <label className="field">
                <span style={styleLibelle}>
                  <Icon name="lock" size={16} />
                  کد تأیید ۶ رقمی
                </span>
                <input
                  dir="ltr"
                  required
                  inputMode="numeric"
                  autoComplete="one-time-code"
                  maxLength={6}
                  value={code}
                  onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))}
                  placeholder="۱۲۳۴۵۶"
                  autoFocus
                  style={{ letterSpacing: 6, textAlign: "center", fontSize: "1.1rem" }}
                />
              </label>
              <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
                {enCours ? "در حال بررسی…" : "ورود به حساب کاربری"}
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
            <button
              type="button"
              className="btn btn--ghost btn--block"
              style={{ marginTop: 6 }}
              disabled={enCours}
              onClick={() => {
                setEtape("formulaire");
                setCode("");
                setRenvoiDans(0);
              }}
            >
              ویرایش شماره یا مشخصات
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
