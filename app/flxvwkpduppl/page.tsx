// Server action inchangée — seule l'URL de la page devient discrète.
import { connexionAdmin } from "@/app/admin/actions";
import { genererDefi } from "@/lib/captcha-admin";
import { CHEMIN_CONNEXION_ADMIN } from "@/lib/auth";

export const dynamic = "force-dynamic";

export const metadata = { title: "ورود مدیران — زیبولوژی", robots: { index: false } };

export default async function AdminLoginPage({
  searchParams,
}: {
  searchParams: Promise<{ etat?: string; message?: string }>;
}) {
  const params = await searchParams;
  // چالش کپچا در هر بارگذاری تازه می‌شود (توکن یک‌بارمصرف + ۱۰ دقیقه اعتبار).
  const defi = genererDefi();

  return (
    <main>
      <div className="auth-shell">
        <div className="auth-card">
          <p className="eyebrow">ناحیه مدیریت</p>
          <h1 style={{ marginBottom: 8 }}>ورود مدیران</h1>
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
            <label className="field">
              <span>پاسخ امنیتی — حاصل عبارت تصویر را وارد کنید (ارقام فارسی هم پذیرفته است)</span>
              <input
                type="text"
                name="captchaReponse"
                inputMode="numeric"
                autoComplete="off"
                required
                placeholder="؟"
                dir="ltr"
              />
            </label>
            <svg
              viewBox={`0 0 ${defi.largeur} ${defi.hauteur}`}
              role="img"
              aria-label="عبارت امنیتی — حاصل آن را در کادر پاسخ امنیتی وارد کنید"
              style={{
                display: "block",
                width: "100%",
                maxWidth: 265,
                marginBottom: 6,
                background: "#f2f4f3",
                border: "1px solid #d8dedb",
                borderRadius: 10,
              }}
            >
              {defi.points.map((p, i) => (
                <circle key={`pt${i}`} cx={p.x} cy={p.y} r={p.r} fill="#b9c4c0" />
              ))}
              {defi.bruits.map((b, i) => (
                <path key={`br${i}`} d={b} fill="none" stroke="#a9b6b1" strokeWidth={1.3} opacity={0.55} />
              ))}
              {defi.traits.map((t, i) => (
                <path
                  key={`tr${i}`}
                  d={t}
                  fill="none"
                  stroke="#2c6e63"
                  strokeWidth={3}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              ))}
            </svg>
            <input type="hidden" name="captchaToken" value={defi.token} />
            <p className="muted" style={{ margin: "0 0 14px", fontSize: "0.8rem" }}>
              عبارت خوانا نیست؟{" "}
              <a href={CHEMIN_CONNEXION_ADMIN}>عبارت جدید بگیر ↻</a>
            </p>
            <button className="btn btn--primary btn--block" type="submit">
              ورود
            </button>
          </form>
        </div>
      </div>
    </main>
  );
}
