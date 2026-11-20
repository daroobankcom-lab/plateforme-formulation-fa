import { NextRequest, NextResponse } from "next/server";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";
import { demanderCode, normaliserTelephone, type OtpBut } from "@/lib/otp";

export const dynamic = "force-dynamic";

/* POST /api/otp/send — ارسال کد تأیید پیامکی.
   بدنهٔ درخواست : { "telephone": "09123456789", "but": "login" | "download" }
   پاسخ موفق    : { "ok": true, "expireEnS": 600, "renvoiApresS": 90 }

   محدودیت‌ها (پیش از هر ارسال — هزینهٔ پیامک) :
     • حداکثر ۲ ارسال موفق در هر ۳ دقیقه برای هر شماره — در هستهٔ OTP
       (lib/otp.ts) با شمارش ارسال‌های موفق (نه تلاش‌ها) اعمال می‌شود؛
     • ۱۰ درخواست / ۱۰ دقیقه برای هر IP — ضد ارسال انبوه به شماره‌های
       مختلف ;
     • فاصلهٔ حداقلی ۹۰ ثانیه‌ای بین دو ارسال برای یک شماره. */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const but: OtpBut | null = body.but === "login" ? "login" : body.but === "download" ? "download" : null;
  if (!but) {
    return NextResponse.json({ error: "نوع درخواست نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }

  const telephone = normaliserTelephone(typeof body.telephone === "string" ? body.telephone : "");
  if (!telephone) {
    return NextResponse.json(
      { error: "شمارهٔ موبایل معتبر نیست. نمونه: 09123456789" },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // محدودیت هر IP — ضد ارسال انبوه به شماره‌های مختلف. سقف هر شماره
  // (۲ کد / ۳ دقیقه) در lib/otp.ts و فقط روی ارسال‌های موفق اعمال می‌شود.
  const parIp = tentative("otp-send-ip", ipClient(req.headers));
  if (!parIp.ok) {
    return NextResponse.json(
      { error: "درخواست‌های زیادی از این نشانی انجام شده است؛ کمی بعد دوباره تلاش کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, parIp.reessayerDans)), ...enTetesPrives() } },
    );
  }

  try {
    const resultat = await demanderCode(telephone, but);
    if (!resultat.ok) {
      const enTetes: Record<string, string> = enTetesPrives();
      if (resultat.statut === 429 && resultat.attenteS) enTetes["Retry-After"] = String(resultat.attenteS);
      // «code» (مثل SMS_NON_CONFIGURE) به کلاینت می‌رسد تا رابط کاربری
      // پیام مناسب و دقیق نشان دهد — نه خطای کلی «سرور».
      return NextResponse.json(
        resultat.code ? { error: resultat.erreur, code: resultat.code } : { error: resultat.erreur },
        { status: resultat.statut, headers: enTetes },
      );
    }
    return NextResponse.json(
      { ok: true, expireEnS: resultat.expireEnS, renvoiApresS: resultat.renvoiApresS },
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
