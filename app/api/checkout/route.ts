import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { getCart, computeCartLines, clearCart } from "@/lib/cart";
import { creerOrder, marquerEchoue, marquerPaiementInitie, marquerPaye } from "@/lib/orders";
import { initierPaiement, paiementDisponible } from "@/lib/payment";
import { enregistrerAchat } from "@/lib/purchase";
import { trouverCompte, profilComplet } from "@/lib/users";
import { notifierAchatReussi } from "@/lib/notifications-achat";
import { appliquerLimiteGlobale, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

/* POST /api/checkout — ثبت سفارش و هدایت به درگاه پرداخت معتبر */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json(
      { error: "برای تکمیل خرید ابتدا وارد شوید." },
      { status: 401, headers: enTetesPrives() },
    );
  }

  const limite = tentative("checkout", `${ipClient(req.headers)}|${email}`);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شد. کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  const cartId = req.cookies.get("cart_id")?.value;
  const cart = await getCart(cartId);
  if (!cart || cart.items.length === 0) {
    return NextResponse.json(
      { error: "سبد خرید شما خالی است." },
      { status: 400, headers: enTetesPrives() },
    );
  }

  const { lines, total } = computeCartLines(cart);
  if (lines.length === 0) {
    return NextResponse.json(
      { error: "سبد خرید شما خالی است." },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // هیچ کتابی با قیمت صفر یا قیمت نامشخص قابل سفارش نیست.
  const sansPrix = lines.filter((line) => !(Number.isSafeInteger(line.prix) && line.prix > 0));
  if (sansPrix.length > 0) {
    return NextResponse.json(
      {
        error: "قیمت یکی از محصولات هنوز معتبر و قابل پرداخت نیست. سفارش با مبلغ صفر ثبت نمی‌شود؛ سبد خرید شما محفوظ است.",
        sansPrix: sansPrix.map((line) => line.slug),
      },
      { status: 409, headers: enTetesPrives() },
    );
  }

  // پروفایل قبل از ایجاد سفارش باید کامل باشد؛ سبد خرید دست‌نخورده می‌ماند.
  try {
    const compte = await trouverCompte(email);
    if (!compte || (compte.role !== "admin" && !profilComplet(compte))) {
      return NextResponse.json(
        {
          error: "برای تکمیل خرید، ابتدا پروفایل خود را کامل کنید: نام و نام خانوادگی، کد ملی و تأیید ایمیل/شمارهٔ تماس.",
          redirection: "/account?next=/cart",
        },
        { status: 409, headers: enTetesPrives() },
      );
    }
  } catch (e) {
    console.error("[api/checkout] خطا در بررسی پروفایل :", e instanceof Error ? e.message : e);
    return NextResponse.json(
      { error: "خطا در بررسی پروفایل؛ دوباره تلاش کنید." },
      { status: 500, headers: enTetesPrives() },
    );
  }

  // پیش از ساخت سفارش مطمئن شویم روش پرداخت پیکربندی شده است.
  const availability = paiementDisponible();
  if (!availability.ok) {
    return NextResponse.json(
      { error: availability.erreur || "درگاه پرداخت آنلاین برای این محیط پیکربندی نشده است؛ سبد خرید شما محفوظ است." },
      { status: 503, headers: enTetesPrives() },
    );
  }

  let orderRef: string | null = null;
  try {
    const order = await creerOrder(email, lines, total);
    orderRef = order.ref;

    // درخواست پرداخت یک فراخوانی شبکه‌ای است؛ نتیجه هرگز به‌تنهایی دسترسی ایجاد نمی‌کند.
    const payment = await initierPaiement(order);
    if (!payment.ok) {
      await marquerEchoue(order.ref);
      return NextResponse.json(
        { error: payment.error || "ایجاد درخواست پرداخت ناموفق بود. سبد خرید شما محفوظ است." },
        { status: 502, headers: enTetesPrives() },
      );
    }

    // فقط محیط توسعه می‌تواند از پرداخت نمایشی استفاده کند.
    if (payment.provider === "demo") {
      const paidOrder = await marquerPaye(order.ref, payment.provider, payment.paymentRef);
      if (!paidOrder) {
        return NextResponse.json(
          { error: "ثبت وضعیت پرداخت آزمایشی ناموفق بود؛ دسترسی فعال نشد." },
          { status: 500, headers: enTetesPrives() },
        );
      }

      for (const line of lines) {
        await enregistrerAchat(email, line.type, line.slug);
      }
      if (cartId) await clearCart(cartId);
      await notifierAchatReussi(paidOrder);

      return NextResponse.json(
        { ok: true, redirect: `/checkout/success/${order.ref}` },
        { headers: enTetesPrives() },
      );
    }

    // رفرنس درگاه باید پیش از تحویل لینک پرداخت به کاربر در PostgreSQL ذخیره شود.
    if (!payment.redirectUrl || !payment.paymentRef) {
      await marquerEchoue(order.ref);
      return NextResponse.json(
        { error: "پاسخ درگاه پرداخت ناقص بود؛ دسترسی فعال نشد." },
        { status: 502, headers: enTetesPrives() },
      );
    }

    const pending = await marquerPaiementInitie(order.ref, payment.provider, payment.paymentRef);
    if (!pending) {
      return NextResponse.json(
        { error: "ذخیرهٔ شناسهٔ پرداخت انجام نشد؛ لینک پرداخت صادر نشد و دسترسی فعال نیست." },
        { status: 500, headers: enTetesPrives() },
      );
    }

    return NextResponse.json(
      { ok: true, redirect: payment.redirectUrl },
      { headers: enTetesPrives() },
    );
  } catch (e) {
    if (orderRef) {
      try { await marquerEchoue(orderRef); } catch { /* لاگ اصلی حفظ شود */ }
    }
    console.error(
      "[api/checkout] خطا در ثبت سفارش/پرداخت :",
      e instanceof Error ? e.message : e,
    );
    return NextResponse.json(
      { error: "خطا در پردازش پرداخت؛ هیچ دسترسی‌ای فعال نشد و سبد خرید شما محفوظ است. دوباره تلاش کنید یا با پشتیبانی تماس بگیرید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}
