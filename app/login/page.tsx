"use client";

import { useState } from "react";
import Link from "next/link";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [erreur, setErreur] = useState<string | null>(null);
  const [enCours, setEnCours] = useState(false);

  async function soumettre(e: React.FormEvent) {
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
      const sur = next.indexOf("/") === 0 && next.indexOf("//") !== 0;
      window.location.href = sur ? next : "/account";
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
      setEnCours(false);
    }
  }

  return (
    <main>
      <section className="section" style={{ paddingTop: 56, minHeight: "70vh" }}>
        <div className="container" style={{ maxWidth: 440 }}>
          <div style={{ background: "var(--white)", border: "1px solid var(--line)", borderRadius: 18, padding: "36px 34px", boxShadow: "var(--shadow)" }}>
            <p className="eyebrow">خوش آمدید</p>
            <h1 style={{ fontSize: "1.85rem", marginBottom: 6 }}>ورود به حساب کاربری</h1>
            <p className="muted" style={{ margin: "0 0 24px", fontSize: "0.95rem" }}>
              به دوره‌ها و کتابخانه خود دسترسی پیدا کنید.
            </p>

            {erreur && <div className="alert alert--ko">{erreur}</div>}

            <form onSubmit={soumettre}>
              <label className="field">
                <span>ایمیل</span>
                <input type="email" dir="ltr" required value={email} onChange={(e) => setEmail(e.target.value)} placeholder="you@example.com" />
              </label>
              <label className="field">
                <span>رمز عبور</span>
                <input type="password" dir="ltr" required value={password} onChange={(e) => setPassword(e.target.value)} placeholder="••••••••" />
              </label>
              <button className="btn btn--primary btn--block" type="submit" disabled={enCours}>
                {enCours ? "در حال ورود…" : "ورود"}
              </button>
            </form>

            <p className="center" style={{ margin: "20px 0 0", fontSize: "0.92rem" }}>
              حساب ندارید؟ <Link href="/register" style={{ fontWeight: 800 }}>ثبت‌نام رایگان</Link>
            </p>
          </div>
        </div>
      </section>
    </main>
  );
}
