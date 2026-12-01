import { NextRequest, NextResponse } from "next/server";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { tentative } from "@/lib/rate-limit";
import {
  verifierCode,
  identifierContact,
  creerJetonTelechargement,
  NOM_COOKIE_TELECHARGEMENT,
  DUREE_TELECHARGEMENT_S,
  type OtpBut,
} from "@/lib/otp";

export const dynamic = "force-dynamic";

/* POST /api/otp/verify — تأیید کد یک‌بارمصرف (پیامکی یا ایمیلی).
   بدنهٔ درخواست : { "contact": "09123456789 یا name@example.com",
                     "code": "12345", "but": "login" | "download",
                     "nom"?: "نام کاربر" }
   (کلید قدیمی «telephone» هنوز پذیرفته می‌شود — سازگاری.)
   پاسخ موفق    : { "ok": true, "contact": "…" }

   نکته‌ها :
     • هر کد فقط ۵ بار قابل تلاش است؛ سپس باید کد جدید درخواست شود ;
     • کدِ مقصدِ «دانلود» برای «ورود» پذیرفته نمی‌شود (و برعکس) ;
     • پس از تأییدِ موفق کانال پیامک، شماره در جدول telephones_verifies
       ثبت و در پنل مدیریت نمایش داده می‌شود ;
     • این مسیر نشست ورود نمی‌سازد — ورود از /api/auth/otp انجام
       می‌شود؛ اینجا فقط نشست کوتاه دانلود (کوکی otp_dl) صادر می‌شود. */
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

  const brut = typeof body.contact === "string" ? body.contact : typeof body.telephone === "string" ? body.telephone : "";
  const identifie = identifierContact(brut);
  if (!identifie) {
    return NextResponse.json(
      { error: "شمارهٔ موبایل یا ایمیل معتبر نیست. نمونه: 09123456789 یا name@example.com" },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // محدودیت ضد حدسِ پیاپی کد — ۲۰ تلاش / ۱۰ دقیقه برای هر مخاطب.
  const limite = tentative("otp-verify", "contact:" + identifie.valeur);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شده است؛ کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  try {
    const nom = typeof body.nom === "string" ? body.nom.trim().slice(0, 80) : undefined;
    const resultat = await verifierCode(
      brut,
      typeof body.code === "string" ? body.code : "",
      but,
      nom || undefined,
    );
    if (!resultat.ok) {
      return NextResponse.json(
        resultat.tentativesRestantes !== undefined
          ? { error: resultat.erreur, tentativesRestantes: resultat.tentativesRestantes }
          : { error: resultat.erreur },
        { status: resultat.statut, headers: enTetesPrives() },
      );
    }
    const res = NextResponse.json({ ok: true, contact: resultat.contact }, { headers: enTetesPrives() });
    // دانلود منابع رایگان: نشست کوتاهِ امضاشده صادر می‌شود تا مسیر دانلود
    // (/api/free/download/[slug]) بتواند درخواست را تأیید کند.
    if (but === "download") {
      res.cookies.set(NOM_COOKIE_TELECHARGEMENT, creerJetonTelechargement(resultat.contact), {
        path: "/",
        maxAge: DUREE_TELECHARGEMENT_S,
        httpOnly: true,
        sameSite: "lax",
        secure: process.env.NODE_ENV === "production",
      });
    }
    return res;
  } catch (e) {
    console.error("[api/otp/verify] خطای غیرمنتظره :", e instanceof Error ? e.message : e);
    return NextResponse.json(
      { error: "خطایی در سرور رخ داد؛ دوباره تلاش کنید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}
