"use client";

import { useEffect, useState } from "react";
import Icon from "@/components/Icon";

/**
 * صفحهٔ یکپارچهٔ «ورود / ثبت‌نام» — تنها مسیر دسترسی به حساب کاربری.
 *
 * ورود و ساخت حساب در همین یک صفحه و با همان سیستم کد پیامکی (OTP)
 * انجام می‌شوند: کاربر شمارهٔ موبایل (الزامی)، نام (الزامی — برای
 * گواهینامهٔ دوره‌ها) و ایمیل (اختیاری) را وارد می‌کند، کد ۶ رقمی
 * دریافت می‌کند و اگر حساب نداشته باشد به‌طور خودکار و رایگان ساخته
 * می‌شود. کاربران قدیمی هم با همان شماره وارد می‌شوند.
 *
 * ورود کلاسیک با ایمیل/رمز عبور فقط یک راه‌ جایگزینِ پنهان برای
 * حساب‌های قدیمیِ پیش از یکپارچه‌سازی است (ثبت‌نام جدید با رمز عبور
 * وجود ندارد — صفحهٔ /register برای همیشه به همین صفحه بازگردانی
 * می‌شود).
 */

function destinationSure(next: string, defaut = "/account"): string {
  if (!next) return defaut;
  if (next.length > 512) return defaut;
  if (!next.startsWith("/")) return defaut;
  if (next.startsWith("//")) return defaut;
  if (next.startsWith("/\\")) return defaut;
  if (/[\\\u0000-\u001f\u007f]/.test(next)) return defaut;
  return next;
}

const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

export default function LoginPage() {
  const [mode, setMode] = useState<"otp" | "email">("otp");

  /* --- مرحلهٔ ورود پیامکی --- */
  const [etape, setEtape] = useState<"tel" | "code">("tel");
  const [telephone, setTelephone] = useState("");
  const [nom, setNom] = useState("");
  const [emailContact, setEmailContact] = useState("");
  const [code, setCode] = useState("");
  const [renvoiDans, setRenvoiDans] = useState(0);

  /* --- ورود کلاسیک با ایمیل --- */
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [erreur, setErreur] = useState<string | null>(null);
  const [enCours, setEnCours] = useState(false);

  /* شمارش معکوس ارسال مجدد کد */
  useEffect(() => {
    if (renvoiDans <= 0) return;
    const t = setTimeout(() => setRenvoiDans((v) => v - 1), 1000);
    return () => clearTimeout(t);
  }, [renvoiDans]);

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
        body: JSON.stringify({ telephone, code, nom, email: emailContact }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "ورود ناموفق بود.");
      const next = new URLSearchParams(window.location.search).get("next") || "";
      window.location.href = destinationSure(next);
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  async function connexionEmail(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    setEnCours(true);
    try {
      const res = await fetch("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "ورود ناموفق بود.");
      const next = new URLSearchParams(window.location.search).get("next") || "";
      window.location.href = destinationSure(next);
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  const lienBascule: React.CSSProperties = {
    background: "none",
    border: "none",
    padding: 0,
    cursor: "pointer",
    font: "inherit",
    textDecoration: "underline",
    color: "inherit",
    fontWeight: 700,
  };

  return (
    <main>
      <section className="auth-shell">
        <div className="auth-card" style={{ marginInline: "auto" }}>
          <p className="eyebrow">خوش آمدید</p>
          <h1>ورود یا ثبت‌نام</h1>
          <p className="muted" style={{ margin: "0 0 24px", fontSize: "0.95rem" }}>
            {mode === "otp"
              ? "شمارهٔ موبایل خود را وارد کنید تا کد تأیید پیامکی بگیرید — اگر حساب نداشته باشید، همین‌جا و رایگان ساخته می‌شود."
              : "ورود با ایمیل و رمز عبور (ویژهٔ حساب‌های قدیمی)."}
          </p>

          {erreur && <div className="alert alert--ko">{erreur}</div>}

          {mode === "otp" ? (
            etape === "tel" ? (
              <form onSubmit={envoyerCode}>
                <label className="field">
                  <span style={{ display: "inline-flex", alignItems: "center", gap: 7 }}>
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
                  <span style={{ display: "inline-flex", alignItems: "center", gap: 7 }}>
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
                  <span style={{ display: "inline-flex", alignItems: "center", gap: 7 }}>
                    <Icon name="mail" size={16} />
                    ایمیل <span className="muted">(اختیاری)</span>
                  </span>
                  <input
                    type="email"
                    dir="ltr"
                    autoComplete="email"
                    value={emailContact}
                    onChange={(e) => setEmailContact(e.target.value)}
                    placeholder="you@example.com"
                  />
                </label>
                <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
                  {enCours ? "در حال ارسال کد…" : "دریافت کد تأیید"}
                </button>
              </form>
            ) : (
              <div>
                <p style={{ margin: "0 0 14px", fontSize: "0.92rem" }}>
                  کد ۶ رقمی به <strong dir="ltr">{telephone}</strong> ارسال شد.{" "}
                  <button
                    type="button"
                    style={lienBascule}
                    onClick={() => {
                      setEtape("tel");
                      setCode("");
                      setRenvoiDans(0);
                    }}
                  >
                    ویرایش شماره
                  </button>
                </p>
                <form onSubmit={verifierEtEntrer}>
                  <label className="field">
                    <span>کد تأیید</span>
                    <input
                      dir="ltr"
                      required
                      inputMode="numeric"
                      autoComplete="one-time-code"
                      maxLength={6}
                      value={code}
                      onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))}
                      placeholder="۱۲۳۴۵۶"
                      style={{ letterSpacing: 6, textAlign: "center", fontSize: "1.1rem" }}
                    />
                  </label>
                  <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
                    {enCours ? "در حال بررسی…" : "ورود"}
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
            )
          ) : (
            <form onSubmit={connexionEmail}>
              <label className="field">
                <span>ایمیل</span>
                <input
                  type="email"
                  dir="ltr"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="you@example.com"
                />
              </label>
              <label className="field">
                <span>رمز عبور</span>
                <input
                  type="password"
                  dir="ltr"
                  required
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="••••••••"
                />
              </label>
              <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
                {enCours ? "در حال ورود…" : "ورود"}
              </button>
            </form>
          )}

          <p className="auth-alt">
            {mode === "otp" ? (
              <>
                حساب قدیمی با ایمیل و رمز عبور دارید؟{" "}
                <button type="button" style={lienBascule} onClick={() => setMode("email")}>
                  کلیک کنید
                </button>
              </>
            ) : (
              <>
                ورود یا ثبت‌نام با کد پیامکی؟{" "}
                <button type="button" style={lienBascule} onClick={() => setMode("otp")}>
                  کلیک کنید
                </button>
              </>
            )}
          </p>
        </div>
      </section>
    </main>
  );
}
