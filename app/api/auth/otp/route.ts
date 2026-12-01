import { NextRequest, NextResponse } from "next/server";
import { creerJeton } from "@/lib/auth";
import { sansSecret, connecterOuCreerParTelephone, connecterOuCreerParEmail } from "@/lib/users";
import { verifierCode, identifierContact } from "@/lib/otp";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { reinitialiser, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

/* POST /api/auth/otp — ورود/ثبت‌نام با کد یک‌بارمصرف (پیامکی یا ایمیلی).
   بدنهٔ درخواست : { "contact": "09123456789 یا name@example.com",
                     "code": "12345", "nom"?: "نام" }
   (کلید قدیمی «telephone» هنوز پذیرفته می‌شود — سازگاری.)

   ۱) کد یک‌بارمصرف با هستهٔ مشترک lib/otp بررسی می‌شود (but="login") ;
   ۲) حساب کاربری پیدا یا ساخته می‌شود :
      • موبایل → حسابِ متصل به شماره (ایمیل داخلی {tel}@otp.local) ;
      • ایمیل  → حسابِ با همان نشانی واقعی (ورود با مالکیتِ میل‌باکس) ;
      در هر دو حالت بدون رمز عبور و بدون پرسیدن نام — نام بعداً از پروفایل
      تکمیل می‌شود (POST /api/account) ;
   ۳) کوکی نشست auth_token تنظیم می‌شود — دقیقاً مانند قبل، پس خریدها،
      سفارش‌ها و صفحات حساب بدون هیچ تغییری کار می‌کنند. */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const brut = typeof body.contact === "string" ? body.contact : typeof body.telephone === "string" ? body.telephone : "";
  const identifie = identifierContact(brut);
  if (!identifie) {
    return NextResponse.json(
      { error: "شمارهٔ موبایل یا ایمیل معتبر نیست. نمونه: 09123456789 یا name@example.com" },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // همان سقف مسیر عمومی تأیید کد — ضد حدسِ پیاپی.
  const limite = tentative("otp-verify", "contact:" + identifie.valeur);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شده است؛ کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  const nom = typeof body.nom === "string" ? body.nom.trim().slice(0, 80) : undefined;
  const resultat = await verifierCode(brut, typeof body.code === "string" ? body.code : "", "login", nom || undefined);
  if (!resultat.ok) {
    return NextResponse.json(
      resultat.tentativesRestantes !== undefined
        ? { error: resultat.erreur, tentativesRestantes: resultat.tentativesRestantes }
        : { error: resultat.erreur },
      { status: resultat.statut, headers: enTetesPrives() },
    );
  }

  // موفق: شمارندهٔ تأیید آزاد شود تا کاربرِ درست قفل نماند.
  reinitialiser("otp-verify", "contact:" + identifie.valeur);

  try {
    const { compte, nouveau } =
      identifie.canal === "email"
        ? await connecterOuCreerParEmail(identifie.valeur, nom)
        : await connecterOuCreerParTelephone(identifie.valeur, nom);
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
