import { NextRequest, NextResponse } from "next/server";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";
import { demanderCode, identifierContact, type OtpBut } from "@/lib/otp";
import { verifierJeton } from "@/lib/auth";
import { estCompteTelephone, trouverCompte } from "@/lib/users";

export const dynamic = "force-dynamic";

/* POST /api/otp/send — ارسال کد تأیید پیامکی یا ایمیلی.
   بدنهٔ درخواست : { "contact": "09123456789 یا name@example.com",
                     "but": "login" | "download" }
   (کلید قدیمی «telephone» هنوز پذیرفته می‌شود — سازگاری.)
   پاسخ موفق    : { "ok": true, "expireEnS": 600, "renvoiApresS": 90 }

   تشخیص کانال سمت سرور است: اگر ورودی «@» داشته باشد ایمیل (کد با میل
   سرور ارسال می‌شود)، وگرنه شمارهٔ موبایل ایران (پیامک). کلاینت هیچ
   نقشی در انتخاب کانال ندارد — جعل مسیر ممکن نیست.

   محدودیت‌ها (پیش از هر ارسال — هزینهٔ پیامک/ایمیل) :
     • حداکثر ۲ ارسال موفق در هر ۳ دقیقه برای هر مخاطب — در هستهٔ OTP
       (lib/otp.ts) با شمارش ارسال‌های موفق (نه تلاش‌ها) اعمال می‌شود؛
     • ۱۰ درخواست / ۱۰ دقیقه برای هر IP — ضد ارسال انبوه به مخاطبین
       مختلف ;
     • فاصلهٔ حداقلی ۹۰ ثانیه‌ای بین دو ارسال برای یک مخاطب. */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const but: OtpBut | null =
    body.but === "login"
      ? "login"
      : body.but === "download"
        ? "download"
        : body.but === "profil"
          ? "profil"
          : null;
  if (!but) {
    return NextResponse.json({ error: "نوع درخواست نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }

  const brut = typeof body.contact === "string" ? body.contact : typeof body.telephone === "string" ? body.telephone : "";
  const identifie = identifierContact(brut);
  if (!identifie) {
    return NextResponse.json(
      { error: "شمارهٔ موبایل یا ایمیل معتبر نیست. نمونه: 09123456789 یا name@example.com" },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // کدِ «تأیید پروفایل» فقط برای کاربرِ واردشده و فقط برای کانالِ مقابلِ
  // کانال ورود او (حساب پیامکی → ایمیل؛ حساب ایمیلی → شمارهٔ موبایل).
  if (but === "profil") {
    const emailSession = verifierJeton(req.cookies.get("auth_token")?.value);
    if (!emailSession) {
      return NextResponse.json(
        { error: "برای تأیید اطلاعات تماس، ابتدا وارد حساب خود شوید." },
        { status: 401, headers: enTetesPrives() },
      );
    }
    const compte = await trouverCompte(emailSession);
    if (!compte) {
      return NextResponse.json({ error: "حساب یافت نشد." }, { status: 401, headers: enTetesPrives() });
    }
    const canalAttendu = estCompteTelephone(compte) ? "email" : "sms";
    if (identifie.canal !== canalAttendu) {
      return NextResponse.json(
        {
          error:
            canalAttendu === "email"
              ? "شما با شمارهٔ موبایل وارد شده‌اید — در پروفایل باید «ایمیل» خود را تأیید کنید."
              : "شما با ایمیل وارد شده‌اید — در پروفایل باید «شمارهٔ موبایل» خود را تأیید کنید.",
        },
        { status: 400, headers: enTetesPrives() },
      );
    }
    if (identifie.canal === "email" && identifie.valeur.toLowerCase().endsWith("@otp.local")) {
      return NextResponse.json(
        { error: "نشانی واردشده ایمیل داخلی سیستم است — نشانی ایمیل واقعی خود را وارد کنید." },
        { status: 400, headers: enTetesPrives() },
      );
    }
  }

  // محدودیت هر IP — ضد ارسال انبوه به مخاطبین مختلف. سقف هر مخاطب
  // (۲ کد / ۳ دقیقه) در lib/otp.ts و فقط روی ارسال‌های موفق اعمال می‌شود.
  const parIp = tentative("otp-send-ip", ipClient(req.headers));
  if (!parIp.ok) {
    return NextResponse.json(
      { error: "درخواست‌های زیادی از این نشانی انجام شده است؛ کمی بعد دوباره تلاش کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, parIp.reessayerDans)), ...enTetesPrives() } },
    );
  }

  try {
    const resultat = await demanderCode(brut, but);
    if (!resultat.ok) {
      const enTetes: Record<string, string> = enTetesPrives();
      if (resultat.statut === 429 && resultat.attenteS) enTetes["Retry-After"] = String(resultat.attenteS);
      // «code» (مثل SMS_NON_CONFIGURE / EMAIL_NON_CONFIGURE) به کلاینت
      // می‌رسد تا رابط کاربری پیام مناسب و دقیق نشان دهد.
      return NextResponse.json(
        resultat.code ? { error: resultat.erreur, code: resultat.code } : { error: resultat.erreur },
        { status: resultat.statut, headers: enTetes },
      );
    }
    return NextResponse.json(
      { ok: true, canal: identifie.canal, expireEnS: resultat.expireEnS, renvoiApresS: resultat.renvoiApresS },
      { headers: enTetesPrives() },
    );
  } catch (e) {
    console.error("[api/otp/send] خطای غیرمنتظره :", e instanceof Error ? e.message : e);
    return NextResponse.json(
      { error: "خطایی در سرور رخ داد؛ دوباره تلاش کنید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}
