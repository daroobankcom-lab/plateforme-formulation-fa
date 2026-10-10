import { connexionAdmin } from "../actions";

export const metadata = { title: "ورود مدیران — کاسمتیک‌پرو", robots: { index: false } };

export default async function AdminLoginPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  const params = await searchParams;

  return (
    <main className="auth-layout">
      <div className="container">
        <div className="auth-box">
          <p className="eyebrow">ناحیه مدیریت</p>
          <h1 style={{ fontSize: "1.85rem", marginBottom: 8 }}>ورود مدیران</h1>
          <p className="muted" style={{ margin: "0 0 22px", fontSize: "0.93rem" }}>
            دسترسی محدود به مدیران سایت.
          </p>

          {params.etat && (
            <div className={"alert " + (params.etat === "ok" ? "alert--ok" : "alert--ko")}>
              {params.message || "خطایی رخ داد."}
            </div>
          )}

          <form action={connexionAdmin}>
            <label className="field">
              <span>نام کاربری</span>
              <input type="text" name="utilisateur" required dir="ltr" />
            </label>
            <label className="field">
              <span>رمز عبور</span>
              <input type="password" name="motDePasse" required dir="ltr" />
            </label>
            <button className="btn btn--primary btn--block" type="submit">
              ورود
            </button>
          </form>
        </div>
      </div>
    </main>
  );
}
