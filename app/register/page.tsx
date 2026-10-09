"use client";

import { useState } from "react";
import Link from "next/link";

export default function RegisterPage() {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [erreur, setErreur] = useState<string | null>(null);
  const [enCours, setEnCours] = useState(false);

  async function soumettre(e: React.FormEvent) {
    e.preventDefault();
    setErreur(null);
    if (password.length < 8) {
      setErreur("رمز عبور باید حداقل ۸ کاراکتر باشد.");
      return;
    }
    setEnCours(true);
    try {
      const res = await fetch("/api/auth/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, password }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "ثبت‌نام ناموفق بود.");
      window.location.href = "/account";
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  return (
    <main>
      <section className="section" style={{ paddingTop: 56, minHeight: "70vh" }}>
        <div className="container" style={{ maxWidth: 460 }}>
          <div style={{ background: "var(--white)", border: "1px solid var(--line)", borderRadius: 18, padding: "36px 34px", boxShadow: "var(--shadow)" }}>
            <p className="eyebrow">عضویت رایگان</p>
            <h1 style={{ fontSize: "1.85rem", marginBottom: 6 }}>ساخت حساب کاربری</h1>
            <p className="muted" style={{ margin: "0 0 24px", fontSize: "0.95rem" }}>
              چند ثانیه وقت بگذارید تا مسیر یادگیری‌تان آغاز شود.
            </p>

            {erreur && <div className="alert alert--ko">{erreur}</div>}

            <form onSubmit={soumettre}>
              <label className="field">
                <span>نام و نام خانوادگی</span>
                <input type="text" required value={name} onChange={(e) => setName(e.target.value)} placeholder="مثال: سارا محمدی" />
              </label>
              <label className="field">
                <span>ایمیل</span>
                <input type="email" dir="ltr" required value={email} onChange={(e) => setEmail(e.target.value)} placeholder="you@example.com" />
              </label>
              <label className="field">
                <span>رمز عبور</span>
                <input type="password" dir="ltr" required value={password} onChange={(e) => setPassword(e.target.value)} placeholder="حداقل ۸ کاراکتر" />
                <small>رمز عبور شما به‌صورت رمزنگاری‌شده نگهداری می‌شود.</small>
              </label>
              <button className="btn btn--primary btn--block" type="submit" disabled={enCours}>
                {enCours ? "در حال ثبت‌نام…" : "ایجاد حساب"}
              </button>
            </form>

            <p className="center" style={{ margin: "20px 0 0", fontSize: "0.92rem" }}>
              قبلاً ثبت‌نام کرده‌اید؟ <Link href="/login" style={{ fontWeight: 800 }}>ورود</Link>
            </p>
          </div>
        </div>
      </section>
    </main>
  );
}
