import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { getCart, computeCartLines, clearCart } from "@/lib/cart";
import { creerOrder } from "@/lib/orders";
import { initierPaiement } from "@/lib/payment";
import { enregistrerAchat } from "@/lib/purchase";

export const dynamic = "force-dynamic";

/* POST /api/checkout — créer une commande depuis le panier */
export async function POST(req: NextRequest) {
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json({ error: "برای تکمیل خرید ابتدا وارد شوید." }, { status: 401 });
  }

  const cartId = req.cookies.get("cart_id")?.value;
  const cart = getCart(cartId);
  if (!cart || cart.items.length === 0) {
    return NextResponse.json({ error: "سبد خرید شما خالی است." }, { status: 400 });
  }

  const { lines, total } = computeCartLines(cart);
  if (lines.length === 0) {
    return NextResponse.json({ error: "سبد خرید شما خالی است." }, { status: 400 });
  }

  // Créer la commande
  const order = creerOrder(email, lines, total);

  // Initier le paiement
  const payment = initierPaiement(order);

  if (!payment.ok) {
    return NextResponse.json({ error: payment.error || "خطا در پردازش پرداخت." }, { status: 500 });
  }

  // Mode démo : marquer comme payé immédiatement et enregistrer les achats
  if (payment.provider === "demo") {
    const { marquerPaye } = await import("@/lib/orders");
    marquerPaye(order.ref, payment.provider, payment.paymentRef);

    // Enregistrer chaque article comme achat (pour compatibilité avec l'ancien système)
    for (const line of lines) {
      enregistrerAchat(email, line.type, line.slug);
    }

    // Vider le panier
    clearCart(cartId!);

    // Rediriger vers la page de succès
    return NextResponse.json({
      ok: true,
      redirect: `/checkout/succes/${order.ref}`,
    });
  }

  // Mode réel : rediriger vers la passerelle
  if (payment.redirectUrl) {
    return NextResponse.json({
      ok: true,
      redirect: payment.redirectUrl,
    });
  }

  return NextResponse.json({ error: "Configuration de paiement invalide." }, { status: 500 });
}
