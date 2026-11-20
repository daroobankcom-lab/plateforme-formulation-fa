import { NextRequest, NextResponse } from "next/server";
import { creerJeton } from "@/lib/auth";
import { sansSecret, connecterOuCreerParTelephone } from "@/lib/users";
import { verifierCode, normaliserTelephone } from "@/lib/otp";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { reinitialiser, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

/* POST /api/auth/otp — ورود/ثبت‌نام با کد پیامکی.
   بدنهٔ درخواست : { "telephone": "09123456789", "code": "123456", "nom"?: "نام" }

   ۱) کد یک‌بارمصرف با هستهٔ مشترک lib/otp بررسی می‌شود (but="login") ;
   ۲) حساب کاربری پیدا یا ساخته می‌شود (بدون رمز عبور) ;
   ۳) کوکی نشست auth_token تنظیم می‌شود — دقیقاً مانند ورود ایمیلی، پس
      خریدها، سفارش‌ها و صفحات حساب بدون هیچ تغییری کار می‌کنند. */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const telephone = normaliserTelephone(typeof body.telephone === "string" ? body.telephone : "");
  if (!telephone) {
    return NextResponse.json(
      { error: "شمارهٔ موبایل معتبر نیست. نمونه: 09123456789" },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // همان سقف مسیر عمومی تأیید کد — ضد حدسِ پیاپی.
  const limite = tentative("otp-verify", "tel:" + telephone);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شده است؛ کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  const nom = typeof body.nom === "string" ? body.nom.trim().slice(0, 80) : undefined;
  const emailContact = typeof body.email === "string" ? body.email.trim().slice(0, 120) : "";
  // ایمیل اختیاری است — اما اگر پر شده باشد باید معتبر باشد.
  if (emailContact && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(emailContact)) {
    return NextResponse.json(
      { error: "ایمیل واردشده معتبر نیست." },
      { status: 400, headers: enTetesPrives() },
    );
  }
  const resultat = await verifierCode(telephone, typeof body.code === "string" ? body.code : "", "login", nom || undefined);
  if (!resultat.ok) {
    return NextResponse.json(
      resultat.tentativesRestantes !== undefined
        ? { error: resultat.erreur, tentativesRestantes: resultat.tentativesRestantes }
        : { error: resultat.erreur },
      { status: resultat.statut, headers: enTetesPrives() },
    );
  }

  // موفق: شمارندهٔ تأیید آزاد شود تا کاربرِ درست قفل نماند.
  reinitialiser("otp-verify", "tel:" + telephone);

  try {
    const { compte, nouveau } = await connecterOuCreerParTelephone(telephone, nom, emailContact || undefined);
    const token = creerJeton(compte.email);
    const res = NextResponse.json(
      { success: true, user: sansSecret(compte), nouveau },
      { headers: enTetesPrives() },
    );
    res.cookies.set("auth_token", token, {
      path: "/",
      maxAge: 60 * 60 * 24 * 30,
      httpOnly: true,
      sameSite: "lax",
      secure: process.env.NODE_ENV === "production",
    });
    return res;
  } catch (e) {
    console.error("[api/auth/otp] خطا در ایجاد حساب :", e instanceof Error ? e.message : e);
    return NextResponse.json(
      { error: "خطایی در ورود رخ داد؛ دوباره تلاش کنید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}
