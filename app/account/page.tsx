"use client";

/* حساب کاربری: دوره‌های من + کتابخانه من + اطلاعات حساب — نسخه ۲
   (logique API inchangée : fetch /api/account, /api/auth/logout) */

import { useEffect, useState } from "react";
import Link from "next/link";
import BookCover from "@/components/BookCover";
import Icon from "@/components/Icon";
import { destinationSure } from "@/components/FormulaireAuth";

type Compte = {
  user: {
    name: string;
    email: string;
    telephone?: string;
    emailContact?: string;
    codeMelli?: string;
    /** حسابِ ورود با موبایل؟ (کانال ورود = پیامک → باید ایمیل تأیید شود) */
    compteTelephone?: boolean;
    /** پروفایل خرید کامل است؟ (نام + کد ملی + کانال مقابل تأییدشده) */
    profilComplet?: boolean;
  } | null;
  books: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    auteur: string;
    slug: string;
    urlSlug: string;
    pages: number;
    format: string;
    couleur: string;
    couverture: string | null;
    telechargeable: boolean;
  }[];
  courses: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    slug: string;
    urlSlug: string;
    niveau: string;
    seances: number;
    dureeHeures: number;
    couleur: string;
    montant: string;
  }[];
  /** Formations en ligne achetées (pages /online-cosmetic-formulation-courses). */
  formations: {
    ref: string;
    date: string;
    titre: string;
    sousTitre: string;
    slug: string;
    niveau: string;
    seances: number;
    dureeHeures: number;
    montant: string;
  }[];
};

const TEINTES: Record<string, string> = {
  pin: "var(--mint-l)",
  laiton: "var(--brass-l)",
  argile: "var(--blush-l)",
  prune: "var(--orchid-l)",
  sauge: "var(--mint)",
  encre: "var(--mist)",
};

export default function AccountPage() {
  const [compte, setCompte] = useState<Compte | null>(null);
  const [chargement, setChargement] = useState(true);
  const [nom, setNom] = useState("");
  const [nomEnCours, setNomEnCours] = useState(false);
  const [nomMessage, setNomMessage] = useState<{ ok: boolean; texte: string } | null>(null);
  /* تکمیل پروفایل خرید (۲۰۲۶-۱۲) : کد ملی + تأیید کانال مقابل با OTP */
  const [melli, setMelli] = useState("");
  const [suivant, setSuivant] = useState<string | null>(null);
  const [contact, setContact] = useState("");
  const [codeContact, setCodeContact] = useState("");
  const [codeEnvoye, setCodeEnvoye] = useState(false);
  const [contactEnCours, setContactEnCours] = useState(false);
  const [contactMessage, setContactMessage] = useState<{ ok: boolean; texte: string } | null>(null);

  /** نرمال‌سازی ارقام فارسی/عربی به لاتین + حذف غیررقمی (کد ملی/کد تأیید). */
  function normaliserChiffres(v: string): string {
    const FA = "۰۱۲۳۴۵۶۷۸۹";
    const AR = "٠١٢٣٤٥٦٧٨٩";
    let out = "";
    for (const c of v) {
      const f = FA.indexOf(c);
      const a = AR.indexOf(c);
      out += f >= 0 ? String(f) : a >= 0 ? String(a) : c;
    }
    return out.replace(/\D/g, "");
  }

  useEffect(() => {
    // مقصدِ بازگشت پس از تکمیل پروفایل (?next=/cart از گیت خرید) — فقط مسیر داخلی.
    const cible = destinationSure(new URLSearchParams(window.location.search).get("next"), "");
    setSuivant(cible || null);

    fetch("/api/account")
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        if (!d || !d.user) {
          // next خود صفحه حفظ می‌شود تا پس از ورود، همان زنجیره ادامه یابد.
          window.location.href = "/login?next=" + encodeURIComponent("/account" + window.location.search);
          return;
        }
        setCompte(d);
        setNom(d?.user?.name || "");
        setMelli(d?.user?.codeMelli || "");
        setChargement(false);
      })
      .catch(() => {
        window.location.href = "/login?next=" + encodeURIComponent("/account" + window.location.search);
      });
  }, []);

  /* پروفایل کامل + مقصد مشخص → انتقال خودکار به ادامهٔ خرید (سبد). */
  useEffect(() => {
    if (compte?.user?.profilComplet && suivant) {
      setNomMessage({ ok: true, texte: "پروفایل شما کامل است ✓ — در حال انتقال به ادامهٔ خرید…" });
      const t = setTimeout(() => {
        window.location.href = suivant;
      }, 1500);
      return () => clearTimeout(t);
    }
  }, [compte?.user?.profilComplet, suivant]);

  function majUser(u: unknown) {
    setCompte((c) => (c && u ? { ...c, user: u as Compte["user"] } : c));
  }

  /* ذخیرهٔ اطلاعات پایهٔ پروفایل : نام و نام خانوادگی (روی گواهینامهٔ دوره‌ها
     درج می‌شود — ثبت‌نام یک‌مرحله‌ای آن را نمی‌پرسد) + کد ملی. */
  async function enregistrerProfil(e: React.FormEvent) {
    e.preventDefault();
    setNomMessage(null);
    const nomPropre = nom.trim();
    const melliNormalise = normaliserChiffres(melli);
    if (nomPropre.length < 3 || nomPropre.length > 120) {
      setNomMessage({ ok: false, texte: "نام و نام خانوادگی باید بین ۳ تا ۱۲۰ نویسه باشد." });
      return;
    }
    if (!/^\d{10}$/.test(melliNormalise)) {
      setNomMessage({ ok: false, texte: "کد ملی باید دقیقاً ۱۰ رقم باشد." });
      return;
    }
    setNomEnCours(true);
    try {
      const res = await fetch("/api/account", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: nomPropre, codeMelli: melliNormalise }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setNomMessage({ ok: false, texte: data.error || "ذخیرهٔ پروفایل ممکن نشد؛ دوباره تلاش کنید." });
        return;
      }
      majUser(data.user);
      setMelli(data?.user?.codeMelli || melliNormalise);
      setNomMessage({ ok: true, texte: "اطلاعات پایهٔ پروفایل ذخیره شد ✓" });
    } catch {
      setNomMessage({ ok: false, texte: "خطای شبکه؛ دوباره تلاش کنید." });
    } finally {
      setNomEnCours(false);
    }
  }

  /* ارسال کد تأیید به کانالِ مقابلِ ورود (حساب پیامکی → ایمیل؛ ایمیلی → موبایل). */
  async function envoyerCodeContact() {
    setContactMessage(null);
    const cible = contact.trim();
    if (!cible) {
      setContactMessage({
        ok: false,
        texte: compte?.user?.compteTelephone ? "نشانی ایمیل خود را وارد کنید." : "شمارهٔ موبایل خود را وارد کنید.",
      });
      return;
    }
    setContactEnCours(true);
    try {
      const res = await fetch("/api/account/profil", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "envoyer", contact: cible }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setContactMessage({ ok: false, texte: data.error || "ارسال کد ممکن نشد؛ کمی بعد دوباره تلاش کنید." });
        return;
      }
      setCodeEnvoye(true);
      setContactMessage({
        ok: true,
        texte: `کد تأیید ۵ رقمی به ${cible} ارسال شد — کد را در کادر زیر وارد کنید (مهلت ۱۰ دقیقه).`,
      });
    } catch {
      setContactMessage({ ok: false, texte: "خطای شبکه؛ دوباره تلاش کنید." });
    } finally {
      setContactEnCours(false);
    }
  }

  /* تأیید کد → کانال مقابل در حساب ثبت و قفل می‌شود. */
  async function verifierCodeContact() {
    setContactMessage(null);
    setContactEnCours(true);
    try {
      const res = await fetch("/api/account/profil", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action: "verifier", contact: contact.trim(), code: normaliserChiffres(codeContact) }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        const reste = typeof data.tentativesRestantes === "number" ? ` (${data.tentativesRestantes} تلاش باقی مانده)` : "";
        setContactMessage({ ok: false, texte: (data.error || "کد تأیید نشد.") + reste });
        return;
      }
      majUser(data.user);
      setCodeEnvoye(false);
      setContact("");
      setCodeContact("");
      setContactMessage({
        ok: true,
        texte: compte?.user?.compteTelephone ? "ایمیل شما تأیید و ثبت شد ✓" : "شمارهٔ موبایل شما تأیید و ثبت شد ✓",
      });
    } catch {
      setContactMessage({ ok: false, texte: "خطای شبکه؛ دوباره تلاش کنید." });
    } finally {
      setContactEnCours(false);
    }
  }

  async function deconnexion() {
    try {
      await fetch("/api/auth/logout", { method: "POST" });
    } catch {}
    window.location.href = "/";
  }

  if (chargement || !compte) {
    return (
      <main>
        <section className="section">
          <div className="container center muted" role="status" aria-live="polite">
            در حال بارگذاری حساب کاربری…
          </div>
        </section>
      </main>
    );
  }

  // حساب‌های پیامکی: به‌جای ایمیل داخلی، شمارهٔ موبایل نمایش داده می‌شود.
  const identifiantAffiche = compte.user?.telephone || compte.user?.email;
  const initiale = (compte.user?.name || identifiantAffiche || "ک").trim().charAt(0).toUpperCase();

  return (
    <main>
      <section className="section section--tight">
        <div className="container">
          {/* سربرگ حساب */}
          <div className="account-head">
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              <div className="avatar" aria-hidden="true">{initiale}</div>
              <div>
                <span className="eyebrow" style={{ margin: 0 }}>حساب کاربری</span>
                <h1 style={{ fontSize: "1.55rem", margin: "2px 0" }}>سلام، {compte.user?.name || "کاربر گرامی"}</h1>
                <p className="meta" style={{ margin: 0 }} dir="ltr">
                  {identifiantAffiche}
                </p>
              </div>
            </div>
            <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
              <Link href="/video-cosmetic-formulation-courses" className="btn btn--light btn--sm">
                مرور دوره‌ها
              </Link>
              <button type="button" onClick={deconnexion} className="btn btn--sm account-logout">
                خروج از حساب
              </button>
            </div>
          </div>

          {/* تکمیل پروفایل خرید (خواست مدیر ۲۰۲۶-۱۲) : نام، کد ملی، ایمیل و
              شمارهٔ تماس. کانالِ ورود قفل است؛ کانالِ مقابل با کد یک‌بارمصرف
              تأیید می‌شود. کامل که شد (و ?next= باشد) خودکار به سبد می‌رود. */}
          <form
            onSubmit={enregistrerProfil}
            className="card"
            style={{ padding: "22px 24px", marginBottom: 30 }}
          >
            <h2 style={{ fontSize: "1.25rem", margin: "0 0 4px" }}>تکمیل پروفایل</h2>
            <p className="muted" style={{ margin: "0 0 18px", fontSize: "0.9rem" }}>
              لازم برای تکمیل خرید و صدور گواهینامهٔ دوره‌ها.
              {!compte?.user?.profilComplet && " تا خرید بعدی، این چهار فیلد را کامل کنید."}
            </p>

            {compte?.user?.profilComplet && (
              <p
                role="status"
                style={{
                  margin: "0 0 16px",
                  padding: "10px 14px",
                  borderRadius: 10,
                  background: "rgba(26,127,55,0.08)",
                  color: "var(--go, #1a7f37)",
                  fontWeight: 700,
                  fontSize: "0.88rem",
                }}
              >
                ✓ پروفایل شما کامل است{suivant ? " — در حال انتقال به ادامهٔ خرید…" : ""}
              </p>
            )}

            <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(250px, 1fr))", gap: 14 }}>
              {/* ۱) نام و نام خانوادگی */}
              <label className="field" style={{ margin: 0 }}>
                <span style={{ display: "block", marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>
                  نام و نام خانوادگی
                </span>
                <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                  برای درج بر روی گواهینامه بسیار مهم است.
                </span>
                <input
                  autoComplete="name"
                  value={nom}
                  onChange={(e) => setNom(e.target.value)}
                  placeholder="مثال: سارا محمدی"
                  maxLength={120}
                />
              </label>

              {/* ۲) کد ملی */}
              <label className="field" style={{ margin: 0 }}>
                <span style={{ display: "block", marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>
                  کد ملی
                </span>
                <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                  ۱۰ رقم — بدون خط تیره.
                </span>
                <input
                  inputMode="numeric"
                  value={melli}
                  onChange={(e) => setMelli(e.target.value)}
                  placeholder="مثال: 0012345678"
                  maxLength={12}
                />
              </label>

              {/* ۳) کانال ورود — تأییدشده و قفل */}
              {compte?.user?.compteTelephone ? (
                <label className="field" style={{ margin: 0 }}>
                  <span style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>
                    شماره تماس
                    <span className="badge badge--pine" style={{ fontWeight: 700, fontSize: "0.7rem" }}>✓ تأییدشده · کانال ورود</span>
                  </span>
                  <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                    شما با این شماره وارد شده‌اید — تغییری لازم ندارد.
                  </span>
                  <input value={compte?.user?.telephone || ""} readOnly dir="ltr" style={{ background: "#f2f4f3" }} />
                </label>
              ) : (
                <label className="field" style={{ margin: 0 }}>
                  <span style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>
                    ایمیل
                    <span className="badge badge--pine" style={{ fontWeight: 700, fontSize: "0.7rem" }}>✓ تأییدشده · کانال ورود</span>
                  </span>
                  <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                    شما با این ایمیل وارد شده‌اید — تغییری لازم ندارد.
                  </span>
                  <input value={compte?.user?.email || ""} readOnly dir="ltr" style={{ background: "#f2f4f3" }} />
                </label>
              )}
            </div>

            <button
              type="submit"
              className="btn btn--primary"
              style={{ marginTop: 16 }}
              disabled={nomEnCours}
            >
              {nomEnCours ? "در حال ذخیره…" : "ذخیرهٔ نام و کد ملی"}
            </button>
            {nomMessage && (
              <p
                role="status"
                style={{ margin: "12px 0 0", fontSize: "0.85rem", fontWeight: 600, color: nomMessage.ok ? "var(--go, #1a7f37)" : "var(--danger, #b3261e)" }}
              >
                {nomMessage.texte}
              </p>
            )}

            <hr className="hairline" style={{ margin: "20px 0 16px" }} />

            {/* ۴) کانالِ مقابلِ ورود — تأیید با کد یک‌بارمصرف */}
            {compte?.user?.compteTelephone ? (
              compte?.user?.emailContact ? (
                <label className="field" style={{ margin: 0 }}>
                  <span style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>
                    ایمیل
                    <span className="badge badge--pine" style={{ fontWeight: 700, fontSize: "0.7rem" }}>✓ تأییدشده</span>
                  </span>
                  <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                    فاکتور و اطلاع‌رسانی‌های خرید به این نشانی می‌رسد.
                  </span>
                  <input value={compte?.user?.emailContact || ""} readOnly dir="ltr" style={{ background: "#f2f4f3" }} />
                </label>
              ) : (
                <div>
                  <span style={{ display: "block", marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>ایمیل (تأیید شود)</span>
                  <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                    برای تأیید مالکیت، کد ۵ رقمی به این ایمیل ارسال می‌شود.
                  </span>
                  <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
                    <input
                      dir="ltr"
                      value={contact}
                      onChange={(e) => setContact(e.target.value)}
                      placeholder="name@example.com"
                      style={{ flex: "1 1 240px" }}
                      inputMode="email"
                      autoComplete="email"
                    />
                    <button type="button" className="btn btn--light" onClick={envoyerCodeContact} disabled={contactEnCours}>
                      {codeEnvoye ? "ارسال دوبارهٔ کد" : "ارسال کد تأیید"}
                    </button>
                  </div>
                  {codeEnvoye && (
                    <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 10 }}>
                      <input
                        dir="ltr"
                        inputMode="numeric"
                        maxLength={5}
                        value={codeContact}
                        onChange={(e) => setCodeContact(e.target.value)}
                        placeholder="کد ۵ رقمی"
                        style={{ flex: "0 1 140px", letterSpacing: 2 }}
                      />
                      <button type="button" className="btn btn--primary" onClick={verifierCodeContact} disabled={contactEnCours}>
                        تأیید ایمیل
                      </button>
                    </div>
                  )}
                </div>
              )
            ) : compte?.user?.telephone ? (
              <label className="field" style={{ margin: 0 }}>
                <span style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>
                  شماره تماس
                  <span className="badge badge--pine" style={{ fontWeight: 700, fontSize: "0.7rem" }}>✓ تأییدشده</span>
                </span>
                <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                  پیامک تأیید خرید به این شماره می‌رسد.
                </span>
                <input value={compte?.user?.telephone || ""} readOnly dir="ltr" style={{ background: "#f2f4f3" }} />
              </label>
            ) : (
              <div>
                <span style={{ display: "block", marginBottom: 4, fontWeight: 700, fontSize: "0.9rem" }}>شماره تماس (تأیید شود)</span>
                <span className="muted" style={{ display: "block", marginBottom: 6, fontSize: "0.78rem" }}>
                  برای تأیید مالکیت، کد ۵ رقمی به این شماره پیامک می‌شود.
                </span>
                <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
                  <input
                    dir="ltr"
                    value={contact}
                    onChange={(e) => setContact(e.target.value)}
                    placeholder="09123456789"
                    style={{ flex: "1 1 240px" }}
                    inputMode="tel"
                    autoComplete="tel"
                  />
                  <button type="button" className="btn btn--light" onClick={envoyerCodeContact} disabled={contactEnCours}>
                    {codeEnvoye ? "ارسال دوبارهٔ کد" : "ارسال کد پیامکی"}
                  </button>
                </div>
                {codeEnvoye && (
                  <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginTop: 10 }}>
                    <input
                      dir="ltr"
                      inputMode="numeric"
                      maxLength={5}
                      value={codeContact}
                      onChange={(e) => setCodeContact(e.target.value)}
                      placeholder="کد ۵ رقمی"
                      style={{ flex: "0 1 140px", letterSpacing: 2 }}
                    />
                    <button type="button" className="btn btn--primary" onClick={verifierCodeContact} disabled={contactEnCours}>
                      تأیید شماره
                    </button>
                  </div>
                )}
              </div>
            )}
            {contactMessage && (
              <p
                role="status"
                style={{ margin: "12px 0 0", fontSize: "0.85rem", fontWeight: 600, color: contactMessage.ok ? "var(--go, #1a7f37)" : "var(--danger, #b3261e)" }}
              >
                {contactMessage.texte}
              </p>
            )}
          </form>

          {/* دوره‌های آنلاین من */}
          {compte.formations.length > 0 && (
            <div style={{ marginBottom: 38 }}>
              <h2 style={{ fontSize: "1.4rem", marginBottom: 4 }}>دوره‌های آنلاین من</h2>
              <p className="muted" style={{ marginBottom: 18 }}>
                دوره‌های آنلاین فرمولاسیون خریداری‌شده؛ برنامهٔ کامل هر دوره در صفحهٔ آن در دسترس است.
              </p>
              <div className="grid grid--2">
                {compte.formations.map((f) => (
                  <Link
                    key={f.ref}
                    href={"/online-cosmetic-formulation-courses/" + f.slug}
                    className="card row-card"
                    style={{ textDecoration: "none", color: "inherit" }}
                  >
                    <div className="row-card__media" style={{ background: TEINTES.pin, color: "var(--forest-700)" }}>
                      <Icon name="broadcast" size={30} />
                    </div>
                    <div className="card-body">
                      <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBottom: 8 }}>
                        {f.niveau}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{f.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {f.sousTitre}
                      </span>
                      <span className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        مشاهدهٔ دوره ←
                      </span>
                    </div>
                  </Link>
                ))}
              </div>
            </div>
          )}

          {/* دوره‌های من */}
          <div style={{ marginBottom: 38 }}>
            <h2 style={{ fontSize: "1.4rem", marginBottom: 4 }}>دوره‌های من</h2>
            <p className="muted" style={{ marginBottom: 18 }}>
              دوره‌های خریداری‌شده شما؛ برای همیشه در دسترس.
            </p>
            {compte.courses.length === 0 ? (
              <div className="empty-box">
                <p className="muted" style={{ margin: "0 0 14px" }}>
                  هنوز در دوره‌ای ثبت‌نام نکرده‌اید. از دوره مبانی شروع کنید!
                </p>
                <Link href="/video-cosmetic-formulation-courses" className="btn btn--primary btn--sm">
                  مشاهده دوره‌ها ←
                </Link>
              </div>
            ) : (
              <div className="grid grid--2">
                {compte.courses.map((c) => (
                  <Link
                    key={c.ref}
                    href={"/video-cosmetic-formulation-courses/" + c.urlSlug + "/learn"}
                    className="card row-card"
                    style={{ textDecoration: "none", color: "inherit" }}
                  >
                    <div className="row-card__media" style={{ background: TEINTES[c.couleur] || "var(--mint-l)", color: "var(--forest-700)" }}>
                      <Icon name="flask" size={30} />
                    </div>
                    <div className="card-body">
                      <span className="badge badge--pine" style={{ alignSelf: "flex-start", marginBottom: 8 }}>
                        {c.niveau}
                      </span>
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{c.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        {c.sousTitre}
                      </span>
                      <span className="btn btn--primary btn--sm" style={{ alignSelf: "flex-start" }}>
                        ورود به فضای دوره ←
                      </span>
                    </div>
                  </Link>
                ))}
              </div>
            )}
          </div>

          {/* کتابخانه من */}
          <div>
            <h2 style={{ fontSize: "1.4rem", marginBottom: 4 }}>کتابخانه من</h2>
            <p className="muted" style={{ marginBottom: 18 }}>
              کتاب‌های خریداری‌شده؛ دانلود نامحدود و دسترسی دائمی.
            </p>
            {compte.books.length === 0 ? (
              <div className="empty-box">
                <p className="muted" style={{ margin: "0 0 14px" }}>
                  کتابخانه شما خالی است. کتاب‌های فروشگاه را ببینید.
                </p>
                <Link href="/books" className="btn btn--primary btn--sm">
                  فروشگاه کتاب ←
                </Link>
              </div>
            ) : (
              <div className="grid grid--2">
                {compte.books.map((b) => (
                  <div key={b.ref} className="card row-card">
                    <div className="row-card__media">
                      <BookCover titre={b.titre} auteur={b.auteur} couleur={b.couleur} image={b.couverture} ratio="bandeau" />
                    </div>
                    <div className="card-body">
                      <strong style={{ fontSize: "1.05rem", display: "block", marginBottom: 4, lineHeight: 1.7 }}>{b.titre}</strong>
                      <span className="meta" style={{ display: "block", marginBottom: 12 }}>
                        خرید {b.date} · {b.pages} صفحه · {b.format}
                      </span>
                      <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                        {b.telechargeable ? (
                          <a href={"/api/books/download/" + b.slug} className="btn btn--primary btn--sm">
                            <Icon name="download" size={16} />
                            دانلود
                          </a>
                        ) : (
                          <span className="pill pill--wait">فایل در حال آماده‌سازی</span>
                        )}
                        <Link href={"/books/" + b.urlSlug} className="btn btn--ghost btn--sm">
                          مشاهده
                        </Link>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </section>
    </main>
  );
}
