import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { verifierPaiement } from "@/lib/payment";
import { marquerPaye, lireOrder } from "@/lib/orders";
import { enregistrerAchat } from "@/lib/purchase";
import { clearCart } from "@/lib/cart";
import { notifierAchatReussi } from "@/lib/notifications-achat";
import { appliquerLimiteGlobale, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

function echec(req: NextRequest, message: string) {
  return NextResponse.redirect(
    new URL("/checkout/failure?error=" + encodeURIComponent(message), req.url),
  );
}

/**
 * GET /api/payment/callback
 * The browser return is not proof of payment. The order owner, saved gateway
 * reference, order amount and server-to-server verification must all match
 * before purchases are written or downloads become available.
 */
export async function GET(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const limite = tentative("checkout", ipClient(req.headers));
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شد. کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return echec(req, "نشست شما منقضی شده است؛ ابتدا وارد حساب خود شوید و وضعیت سفارش را بررسی کنید.");
  }

  const query = Object.fromEntries(req.nextUrl.searchParams.entries());
  const orderRef = query.ref || query.order;
  if (!orderRef) return echec(req, "شناسهٔ سفارش در بازگشت درگاه وجود ندارد.");

  const order = await lireOrder(orderRef);
  if (!order) return echec(req, "سفارش موردنظر یافت نشد.");

  // Callback for another account must never change this order.
  if (order.email !== email.trim().toLowerCase()) {
    return echec(req, "این سفارش متعلق به حساب کاربری شما نیست.");
  }

  // A repeated callback for an already-paid order repairs any interrupted
  // post-payment write. enregistrerAchat() is idempotent by (email,type,slug).
  if (order.statut === "paye") {
    for (const line of order.lines) {
      await enregistrerAchat(order.email, line.type, line.slug);
    }
    const existingCartId = req.cookies.get("cart_id")?.value;
    if (existingCartId) await clearCart(existingCartId);
    return NextResponse.redirect(new URL(`/checkout/success/${order.ref}`, req.url));
  }
  if (order.statut !== "en_attente") {
    return echec(req, "این سفارش در وضعیت قابل پرداخت نیست. سبد خرید خود را بررسی کنید.");
  }

  const verification = await verifierPaiement(order, query);
  if (!verification.ok || !verification.paymentRef) {
    return echec(req, verification.error || "درگاه پرداخت، تراکنش را تأیید نکرد.");
  }

  // A single atomic state transition; no purchase row is written before it succeeds.
  const paidOrder = await marquerPaye(
    order.ref,
    order.paymentProvider,
    verification.paymentRef,
  );
  if (!paidOrder || paidOrder.statut !== "paye") {
    return echec(req, "ثبت نهایی پرداخت انجام نشد؛ دسترسی کتاب فعال نشده است. با پشتیبانی تماس بگیرید.");
  }

  for (const line of paidOrder.lines) {
    await enregistrerAchat(paidOrder.email, line.type, line.slug);
  }

  const cartId = req.cookies.get("cart_id")?.value;
  if (cartId) await clearCart(cartId);

  await notifierAchatReussi(paidOrder);
  return NextResponse.redirect(new URL(`/checkout/success/${paidOrder.ref}`, req.url));
}
