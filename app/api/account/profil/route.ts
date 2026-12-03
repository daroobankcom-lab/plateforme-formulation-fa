import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { sansSecret, trouverCompte, estCompteTelephone, enregistrerContactVerifie } from "@/lib/users";
import { identifierContact, demanderCode, verifierCode } from "@/lib/otp";
import { reinitialiser, tentative, ipClient } from "@/lib/rate-limit";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

/* POST /api/account/profil — تأیید کانالِ مقابلِ ورود در تکمیل پروفایل خرید.
 *
 * بدنهٔ درخواست :
 *   { "action": "envoyer",  "contact": "name@example.com یا 09123456789" }
 *   { "action": "verifier", "contact": "…", "code": "12345" }
 *
 * قاعده (خواست مدیر ۲۰۲۶-۱۲) : کاربری که با «شمارهٔ موبایل» وارد شده باید
 * «ایمیل» خود را همین‌جا با کد یک‌بارمصرف تأیید کند؛ کاربرِ ایمیلی برعکس
 * «شمارهٔ موبایل» را. کانال ورود خودش از قبل تأییدشده است (قفل در UI).
 *
 * امنیت :
 *   • هویت فقط از کوکی امضاشده (auth_token) — هدفِ تأیید قابل جعل نیست ;
 *   • کد با هستهٔ مشترک lib/otp (but="profil") — یک‌بارمصرف، HMAC، سقف
 *     ارسال/تلاش، انقضا ۱۰ دقیقه — همان هستهٔ ورود ;
 *   • کانال هدف باید «مقابل» کانال ورود باشد (در سرور بررسی می‌شود) ;
 *   • سقف حدسِ پیاپی کد، به‌ازای هر مخاطب (همان مسیر ورود).
 */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json({ error: "وارد نشده‌اید." }, { status: 401, headers: enTetesPrives() });
  }

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const action = body.action === "envoyer" ? "envoyer" : body.action === "verifier" ? "verifier" : null;
  const brut = typeof body.contact === "string" ? body.contact.trim() : "";

  if (!action) {
    return NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }

  const compte = await trouverCompte(email);
  if (!compte) {
    return NextResponse.json({ error: "حساب یافت نشد." }, { status: 401, headers: enTetesPrives() });
  }

  const identifie = identifierContact(brut);
  if (!identifie) {
    return NextResponse.json(
      {
        error:
          estCompteTelephone(compte)
            ? "نشانی ایمیل معتبر نیست. نمونه: name@example.com"
            : "شمارهٔ موبایل معتبر نیست. نمونه: 09123456789",
      },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // فقط کانالِ مقابلِ ورود — کانال ورود از قبل تأییدشده است.
  const canalAttendu = estCompteTelephone(compte) ? "email" : "sms";
  if (identifie.canal !== canalAttendu) {
    return NextResponse.json(
      {
        error:
          canalAttendu === "email"
            ? "شما با شمارهٔ موبایل وارد شده‌اید — باید «ایمیل» خود را تأیید کنید."
            : "شما با ایمیل وارد شده‌اید — باید «شمارهٔ موبایل» خود را تأیید کنید.",
      },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // ایمیل داخلیِ سیستم (@otp.local) نشانی واقعی نیست — کدِ آن هرگز تحویل
  // نمی‌شود و کاربر در بن‌بست می‌ماند؛ همان‌جا رد می‌شود.
  if (identifie.canal === "email" && identifie.valeur.toLowerCase().endsWith("@otp.local")) {
    return NextResponse.json(
      { error: "نشانی واردشده ایمیل داخلی سیستم است — نشانی ایمیل واقعی خود را وارد کنید." },
      { status: 400, headers: enTetesPrives() },
    );
  }

  /* ── ارسال کد ── */
  if (action === "envoyer") {
    // همان سقفِ مسیر عمومی ارسال — ضد ارسال انبوه از یک IP.
    const parIp = tentative("otp-send-ip", ipClient(req.headers));
    if (!parIp.ok) {
      return NextResponse.json(
        { error: "درخواست‌های زیادی از این نشانی انجام شده است؛ کمی بعد دوباره تلاش کنید." },
        { status: 429, headers: { "Retry-After": String(Math.max(1, parIp.reessayerDans)), ...enTetesPrives() } },
      );
    }
    try {
      const resultat = await demanderCode(brut, "profil");
      if (!resultat.ok) {
        const enTetes: Record<string, string> = enTetesPrives();
        if (resultat.statut === 429 && resultat.attenteS) enTetes["Retry-After"] = String(resultat.attenteS);
        return NextResponse.json({ error: resultat.erreur }, { status: resultat.statut, headers: enTetes });
      }
      return NextResponse.json(
        { ok: true, canal: identifie.canal, expireEnS: resultat.expireEnS, renvoiApresS: resultat.renvoiApresS },
        { headers: enTetesPrives() },
      );
    } catch (e) {
      console.error("[api/account/profil] خطا در ارسال کد :", e instanceof Error ? e.message : e);
      return NextResponse.json(
        { error: "ارسال کد ممکن نشد؛ کمی بعد دوباره تلاش کنید." },
        { status: 500, headers: enTetesPrives() },
      );
    }
  }

  /* ── تأیید کد ── */
  const code = typeof body.code === "string" ? body.code : "";

  const limite = tentative("otp-verify", "contact:" + identifie.valeur);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شده است؛ کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  try {
    const resultat = await verifierCode(brut, code, "profil");
    if (!resultat.ok) {
      return NextResponse.json(
        resultat.tentativesRestantes !== undefined
          ? { error: resultat.erreur, tentativesRestantes: resultat.tentativesRestantes }
          : { error: resultat.erreur },
        { status: resultat.statut, headers: enTetesPrives() },
      );
    }
    reinitialiser("otp-verify", "contact:" + identifie.valeur);

    // موفق : کانال مقابل در حساب ثبت می‌شود (emailContact یا telephone).
    const maj = await enregistrerContactVerifie(email, identifie);
    if (!maj) {
      return NextResponse.json({ error: "حساب یافت نشد." }, { status: 404, headers: enTetesPrives() });
    }
    return NextResponse.json({ ok: true, user: sansSecret(maj) }, { headers: enTetesPrives() });
  } catch (e) {
    console.error("[api/account/profil] خطا در تأیید کد :", e instanceof Error ? e.message : e);
    return NextResponse.json(
      { error: "تأیید ممکن نشد؛ دوباره تلاش کنید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}
