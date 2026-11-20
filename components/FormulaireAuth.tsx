"use client";

/* فرم یکپارچهٔ ورود/ثبت‌نام با کد پیامکی (OTP) — مشترک بین پنجرهٔ سربرگ
 * (ModaleConnexion) و صفحهٔ /login تا هر دو مسیر همیشه یکدست باشند.
 *
 * فیلدها: شمارهٔ موبایل (الزامی)، نام (الزامی)، نام خانوادگی (الزامی)،
 * ایمیل (الزامی). جریان: فرم → /api/otp/send (but="login") → کد ۵ رقمی →
 * /api/auth/otp → هدایت به مقصد (پارامتر ?next= اگر مسیر داخلی معتبر باشد،
 * وگرنه /account).
 *
 * اعتبارسنجی سمت کاربر پیش از هر درخواست: نرمال‌سازی شمارهٔ ایران
 * (۰۹…، +۹۸۹…، ۰۰۹۸۹…، ارقام فارسی/عربی) با همان قواعد lib/otp.ts و
 * پیام‌های خطای واضح فارسی زیر هر فیلد. خطای «سرویس پیامک فعال نیست»
 * (کد SMS_NON_CONFIGURE از سرور) پیام اختصاصی می‌گیرد تا کاربر بداند
 * مشکل از ورودیِ او نیست.
 *
 * نام و نام خانوادگی در دو فیلد جدا جمع‌آوری و هنگام فراخوانی API با یک
 * فاصله به یک رشتهٔ «nom» تبدیل می‌شوند — قرارداد Backend بدون تغییر. */

import { useEffect, useRef, useState } from "react";
import Icon from "./Icon";

const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

const CHIFFRES_FA = "۰۱۲۳۴۵۶۷۸۹";
const CHIFFRES_AR = "٠١٢٣٤٥٦٧٨٩";
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

/** نرمال‌سازی شمارهٔ موبایل ایران به 09xxxxxxxxx — همان منطق lib/otp.ts
 *  (رونویسی سمت کاربر فقط برای بازخورد فوری؛ سرور همیشه دوباره بررسی می‌کند). */
export function normaliserTelephone(v: string): string | null {
  if (typeof v !== "string") return null;
  let s = "";
  for (const c of v.trim()) {
    const f = CHIFFRES_FA.indexOf(c);
    const a = CHIFFRES_AR.indexOf(c);
    if (f >= 0) s += String(f);
    else if (a >= 0) s += String(a);
    else s += c;
  }
  s = s.replace(/[\s\-().]/g, "");
  if (s.startsWith("+98")) s = "0" + s.slice(3);
  else if (s.startsWith("0098")) s = "0" + s.slice(4);
  else if (s.startsWith("98") && s.length >= 12) s = "0" + s.slice(2);
  else if (/^9\d{9}$/.test(s)) s = "0" + s;
  return /^09\d{9}$/.test(s) ? s : null;
}

/** مقصد امن پس از ورود — فقط مسیر داخلی سایت (ضد open-redirect). */
export function destinationSure(next: string | null | undefined, defaut = "/account"): string {
  if (!next || next.length > 512) return defaut;
  if (!next.startsWith("/")) return defaut;
  if (next.startsWith("//") || next.startsWith("/\\")) return defaut;
  if (/[\\\u0000-\u001f\u007f]/.test(next)) return defaut;
  return next;
}

type ErreursChamps = { telephone?: string; prenom?: string; nomFamille?: string; email?: string };

const MESSAGE_SMS_INACTIF =
  "ارسال کد پیامکی در حال حاضر فعال نیست؛ این مشکل به ورودی شما مربوط نیست. لطفاً بعداً دوباره تلاش کنید یا از صفحهٔ تماس با ما با پشتیبانی در ارتباط باشید.";

export default function FormulaireAuth() {
  const [etape, setEtape] = useState<"formulaire" | "code">("formulaire");
  const [telephone, setTelephone] = useState("");
  const [prenom, setPrenom] = useState("");
  const [nomFamille, setNomFamille] = useState("");
  const [email, setEmail] = useState("");
  const [code, setCode] = useState("");
  const [renvoiDans, setRenvoiDans] = useState(0);
  const [erreur, setErreur] = useState<string | null>(null);
  const [smsInactif, setSmsInactif] = useState(false);
  const [erreursChamps, setErreursChamps] = useState<ErreursChamps>({});
  const [enCours, setEnCours] = useState(false);
  const abortRef = useRef<AbortController | null>(null);

  /* لغو درخواستِ در حال پردازش هنگام خروج از صفحه/بسته شدن پنجره —
     هیچ به‌روزرسانی وضعیتِ یتیم و هیچ درخواست تکراری‌ای باقی نمی‌ماند. */
  useEffect(() => {
    return () => abortRef.current?.abort();
  }, []);

  /* شمارش معکوس ارسال مجدد کد */
  useEffect(() => {
    if (renvoiDans <= 0) return;
    const t = setTimeout(() => setRenvoiDans((v) => v - 1), 1000);
    return () => clearTimeout(t);
  }, [renvoiDans]);

  function valider(): { tel: string | null; erreurs: ErreursChamps } {
    const erreurs: ErreursChamps = {};
    const tel = normaliserTelephone(telephone);
    if (!tel) erreurs.telephone = "شمارهٔ موبایل معتبر نیست. نمونهٔ صحیح: 09123456789";
    const p = prenom.trim();
    if (p.length < 2) erreurs.prenom = "نام را وارد کنید (حداقل ۲ حرف).";
    const n = nomFamille.trim();
    if (n.length < 2) erreurs.nomFamille = "نام خانوادگی را وارد کنید (حداقل ۲ حرف).";
    const e = email.trim();
    if (!e) erreurs.email = "ایمیل را وارد کنید.";
    else if (!EMAIL_RE.test(e)) erreurs.email = "ایمیل واردشده معتبر نیست. نمونه: name@example.com";
    return { tel, erreurs };
  }

  async function envoyerCode(e?: React.FormEvent) {
    if (e) e.preventDefault();
    setErreur(null);
    setSmsInactif(false);
    const { tel, erreurs } = valider();
    setErreursChamps(erreurs);
    if (!tel || Object.keys(erreurs).length) {
      // فوکوس روی نخستین فیلد دارای خطا — بازخورد فوری و قابل فهم.
      const premier = (["telephone", "prenom", "nomFamille", "email"] as const).find((c) => erreurs[c]);
      if (premier) document.getElementById("auth-champ-" + premier)?.focus();
      return;
    }
    setEnCours(true);
    const abort = new AbortController();
    abortRef.current = abort;
    try {
      const res = await fetch("/api/otp/send", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ telephone: tel, but: "login" }),
        signal: abort.signal,
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        if (data.code === "SMS_NON_CONFIGURE") setSmsInactif(true);
        else setErreur(data.error || "ارسال کد ممکن نشد؛ دوباره تلاش کنید.");
        return;
      }
      setEtape("code");
      setRenvoiDans(typeof data.renvoiApresS === "number" ? data.renvoiApresS : 90);
    } catch (e: any) {
      if (e?.name !== "AbortError") setErreur(e?.message || "خطایی رخ داد؛ دوباره تلاش کنید.");
    } finally {
      abortRef.current = null;
      setEnCours(false);
    }
  }

  async function verifierEtEntrer(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    if (code.replace(/\D/g, "").length !== 5) {
      setErreur("کد تأیید باید ۵ رقم باشد.");
      return;
    }
    setEnCours(true);
    const abort = new AbortController();
    abortRef.current = abort;
    try {
      const res = await fetch("/api/auth/otp", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          telephone: normaliserTelephone(telephone),
          code,
          nom: `${prenom.trim()} ${nomFamille.trim()}`.trim(),
          email: email.trim(),
        }),
        signal: abort.signal,
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setErreur(data.error || "ورود ناموفق بود؛ دوباره تلاش کنید.");
        return;
      }
      const next = typeof window !== "undefined" ? new URLSearchParams(window.location.search).get("next") : null;
      window.location.href = destinationSure(next);
    } catch (e: any) {
      if (e?.name !== "AbortError") setErreur(e?.message || "خطایی رخ داد؛ دوباره تلاش کنید.");
    } finally {
      abortRef.current = null;
      setEnCours(false);
    }
  }

  const styleLibelle: React.CSSProperties = { display: "inline-flex", alignItems: "center", gap: 7 };
  const styleErreur: React.CSSProperties = {
    display: "block",
    marginBlockStart: 5,
    fontSize: "0.78rem",
    color: "var(--danger, #b3261e)",
    fontWeight: 600,
  };

  return (
    <div>
      {etape === "formulaire" ? (
        <form onSubmit={envoyerCode} noValidate>
          <label className="field">
            <span style={styleLibelle}>
              <Icon name="phone" size={16} />
              شمارهٔ موبایل <strong style={{ color: "var(--clay-500)" }}>(الزامی)</strong>
            </span>
            <input
              id="auth-champ-telephone"
              dir="ltr"
              inputMode="tel"
              autoComplete="tel"
              value={telephone}
              onChange={(e) => setTelephone(e.target.value)}
              placeholder="09123456789"
              aria-invalid={Boolean(erreursChamps.telephone)}
            />
            {erreursChamps.telephone && <small style={styleErreur}>{erreursChamps.telephone}</small>}
          </label>

          <label className="field">
            <span style={styleLibelle}>
              <Icon name="user" size={16} />
              نام <strong style={{ color: "var(--clay-500)" }}>(الزامی)</strong>
            </span>
            <input
              id="auth-champ-prenom"
              autoComplete="given-name"
              value={prenom}
              onChange={(e) => setPrenom(e.target.value)}
              placeholder="مثال: سارا"
              aria-invalid={Boolean(erreursChamps.prenom)}
            />
            {erreursChamps.prenom && <small style={styleErreur}>{erreursChamps.prenom}</small>}
          </label>

          <label className="field">
            <span style={styleLibelle}>
              <Icon name="users" size={16} />
              نام خانوادگی <strong style={{ color: "var(--clay-500)" }}>(الزامی)</strong>
            </span>
            <input
              id="auth-champ-nomFamille"
              autoComplete="family-name"
              value={nomFamille}
              onChange={(e) => setNomFamille(e.target.value)}
              placeholder="مثال: محمدی"
              aria-invalid={Boolean(erreursChamps.nomFamille)}
            />
            {erreursChamps.nomFamille && <small style={styleErreur}>{erreursChamps.nomFamille}</small>}
          </label>

          <label className="field">
            <span style={styleLibelle}>
              <Icon name="mail" size={16} />
              ایمیل <strong style={{ color: "var(--clay-500)" }}>(الزامی)</strong>
            </span>
            <input
              id="auth-champ-email"
              type="email"
              dir="ltr"
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="name@example.com"
              aria-invalid={Boolean(erreursChamps.email)}
            />
            {erreursChamps.email && <small style={styleErreur}>{erreursChamps.email}</small>}
          </label>

          <small
            className="muted"
            style={{ display: "block", marginBlock: "4px 14px", fontSize: "0.76rem" }}
          >
            نام و نام خانوادگی روی گواهینامهٔ دوره‌های شما درج می‌شود.
          </small>

          <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
            {enCours ? "در حال ارسال کد…" : "دریافت کد تأیید"}
          </button>
        </form>
      ) : (
        <div>
          <p style={{ margin: "0 0 14px", fontSize: "0.92rem" }}>
            کد ۵ رقمی به <strong dir="ltr">{normaliserTelephone(telephone)}</strong> ارسال شد.
          </p>
          <form onSubmit={verifierEtEntrer}>
            <label className="field">
              <span style={styleLibelle}>
                <Icon name="lock" size={16} />
                کد تأیید ۵ رقمی
              </span>
              <input
                dir="ltr"
                required
                inputMode="numeric"
                autoComplete="one-time-code"
                maxLength={5}
                value={code}
                onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 5))}
                placeholder="۱۲۳۴۵"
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
            onClick={() => envoyerCode()}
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

      {smsInactif && (
        <div className="alert alert--ko" role="alert" style={{ marginTop: 14 }}>
          {MESSAGE_SMS_INACTIF}
        </div>
      )}
      {erreur && (
        <div className="alert alert--ko" role="alert" style={{ marginTop: 14 }}>
          {erreur}
        </div>
      )}
    </div>
  );
}
