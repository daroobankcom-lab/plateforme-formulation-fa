"use client";

/* فرم یکپارچهٔ ورود/ثبت‌نام با کد یک‌بارمصرف — مشترک بین پنجرهٔ سربرگ
 * (ModaleConnexion) و صفحهٔ /login تا هر دو مسیر همیشه یکدست باشند.
 *
 * فرم «یک مرحله‌ای» است: فقط یک فیلد — شمارهٔ موبایل یا ایمیل.
 * تشخیص نوع ورودی سمت سرور انجام می‌شود (موبایل → پیامک، ایمیل → میل
 * سرور)؛ این‌جا فقط برای بازخورد فوریِ قبل از درخواست، همان منطق
 * lib/otp.ts رونویسی شده است (سرور همیشه دوباره بررسی می‌کند).
 *
 * نام و نام خانوادگی موقع ثبت‌نام پرسیده نمی‌شود (سفارش کارفرما):
 * حساب بدون نام ساخته می‌شود و کاربر بعداً از پروفایلش (/account) نام
 * کامل را تکمیل می‌کند — لازمِ گواهینامهٔ دوره‌ها همان است.
 *
 * جریان: فرم → /api/otp/send (but="login") → کد ۵ رقمی → /api/auth/otp
 * → هدایت به مقصد (پارامتر ?next= اگر مسیر داخلی معتبر باشد، وگرنه
 * /account).
 *
 * خطای «سرویس پیامک/ایمیل فعال نیست» (کد SMS_NON_CONFIGURE /
 * EMAIL_NON_CONFIGURE از سرور) پیام اختصاصی می‌گیرد تا کاربر بداند
 * مشکل از ورودیِ او نیست. */

import { useEffect, useRef, useState } from "react";
import Icon from "./Icon";

const fa = (n: number) => new Intl.NumberFormat("fa-IR").format(n);

const CHIFFRES_FA = "۰۱۲۳۴۵۶۷۸۹";
const CHIFFRES_AR = "٠١٢٣٤٥٦٧٨٩";

/** نرمال‌سازی شمارهٔ موبایل ایران به 09xxxxxxxxx — همان منطق lib/otp.ts. */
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

const RE_EMAIL = /^[^\s@]{1,64}@[^\s@]{2,}\.[^\s@]{2,}$/;

/** اعتبارسنجی سادهٔ ایمیل — همان قواعد lib/otp.ts. */
export function normaliserEmail(v: string): string | null {
  if (typeof v !== "string") return null;
  const s = v.trim().toLowerCase();
  return s.length <= 254 && RE_EMAIL.test(s) ? s : null;
}

/** تشخیص نوع ورودی: موبایل یا ایمیل (نسخهٔ کلاینتِ identifierContact). */
export function identifierContact(v: string): { canal: "sms" | "email"; valeur: string } | null {
  const brut = (v || "").trim();
  if (brut.includes("@")) {
    const email = normaliserEmail(brut);
    return email ? { canal: "email", valeur: email } : null;
  }
  const telephone = normaliserTelephone(brut);
  return telephone ? { canal: "sms", valeur: telephone } : null;
}

/** مقصد امن پس از ورود — فقط مسیر داخلی سایت (ضد open-redirect). */
export function destinationSure(next: string | null | undefined, defaut = "/account"): string {
  if (!next || next.length > 512) return defaut;
  if (!next.startsWith("/")) return defaut;
  if (next.startsWith("//") || next.startsWith("/\\")) return defaut;
  if (/[\u0000-\u001f\u007f]/.test(next)) return defaut;
  return next;
}

type ErreursChamps = { contact?: string };

const MESSAGE_SERVICE_INACTIF =
  "ارسال کد در حال حاضر فعال نیست؛ این مشکل به ورودی شما مربیت نیست. لطفاً بعداً دوباره تلاش کنید یا از صفحهٔ تماس با ما با پشتیبانی در ارتباط باشید.";

export default function FormulaireAuth() {
  const [etape, setEtape] = useState<"formulaire" | "code">("formulaire");
  const [contact, setContact] = useState("");
  const [code, setCode] = useState("");
  const [renvoiDans, setRenvoiDans] = useState(0);
  const [erreur, setErreur] = useState<string | null>(null);
  const [serviceInactif, setServiceInactif] = useState(false);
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

  function valider(): { identifie: ReturnType<typeof identifierContact>; erreurs: ErreursChamps } {
    const erreurs: ErreursChamps = {};
    const identifie = identifierContact(contact);
    if (!identifie) {
      erreurs.contact = "شمارهٔ موبایل یا ایمیل معتبر نیست. نمونه: 09123456789 یا name@example.com";
    }
    return { identifie, erreurs };
  }

  async function envoyerCode(e?: React.FormEvent) {
    if (e) e.preventDefault();
    setErreur(null);
    setServiceInactif(false);
    const { identifie, erreurs } = valider();
    setErreursChamps(erreurs);
    if (!identifie || Object.keys(erreurs).length) {
      document.getElementById("auth-champ-contact")?.focus();
      return;
    }
    setEnCours(true);
    const abort = new AbortController();
    abortRef.current = abort;
    try {
      const res = await fetch("/api/otp/send", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ contact: identifie.valeur, but: "login" }),
        signal: abort.signal,
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        if (data.code === "SMS_NON_CONFIGURE" || data.code === "EMAIL_NON_CONFIGURE") setServiceInactif(true);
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
    const { identifie } = valider();
    if (!identifie) {
      setEtape("formulaire");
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
          contact: identifie.valeur,
          code,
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
              <Icon name="user" size={16} />
              کاربر محترم، شمارهٔ موبایل یا ایمیل خود را وارد کنید
            </span>
            <input
              id="auth-champ-contact"
              dir="ltr"
              inputMode="text"
              autoComplete="username"
              value={contact}
              onChange={(e) => setContact(e.target.value)}
              placeholder="09123456789 یا name@example.com"
              aria-invalid={Boolean(erreursChamps.contact)}
            />
            {erreursChamps.contact && <small style={styleErreur}>{erreursChamps.contact}</small>}
          </label>

          <small
            className="muted"
            style={{ display: "block", marginBlock: "4px 14px", fontSize: "0.76rem" }}
          >
            اگر حساب نداشته باشید، همین‌جا و رایگان ساخته می‌شود. نام و نام خانوادگی را
            بعداً از پروفایل خودتان تکمیل می‌کنید.
          </small>

          <button type="submit" className="btn btn--primary btn--block" disabled={enCours}>
            {enCours ? "در حال ارسال کد…" : "دریافت کد تأیید"}
          </button>
        </form>
      ) : (
        <div>
          <p style={{ margin: "0 0 14px", fontSize: "0.92rem" }}>
            کد ۵ رقمی به <strong dir="ltr">{identifierContact(contact)?.valeur || contact}</strong> ارسال شد.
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
            ویرایش شماره یا ایمیل
          </button>
        </div>
      )}

      {serviceInactif && (
        <div className="alert alert--ko" role="alert" style={{ marginTop: 14 }}>
          {MESSAGE_SERVICE_INACTIF}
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
