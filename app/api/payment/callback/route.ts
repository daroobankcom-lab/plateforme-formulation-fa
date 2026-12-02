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

/* GET /api/payment/callback — retour de la passerelle de paiement
 *
 * Sécurité (audit 2026-10) : cette route validait une commande SANS
 * authentification. N'importe qui pouvait énumérer les références
 * séquentielles (ORD-2026-00001…) et faire passer une commande en « payée ».
 * Désormais : il faut être connecté ET être le propriétaire de la commande.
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
    // Sans session, on ne peut pas rattacher le paiement à un utilisateur :
    // on renvoie vers la page d'échec au lieu d'agir à l'aveugle.
    return NextResponse.redirect(
      new URL("/checkout/failure?error=" + encodeURIComponent("نشست شما منقضی شده است؛ دوباره وارد شوید."), req.url),
    );
  }

  const query = Object.fromEntries(req.nextUrl.searchParams.entries());
  const verification = verifierPaiement(query);

  if (!verification.ok || !verification.orderRef) {
    return NextResponse.redirect(
      new URL("/checkout/failure?error=" + encodeURIComponent(verification.error || "Paiement échoué"), req.url),
    );
  }

  const order = await lireOrder(verification.orderRef);
  if (!order) {
    return NextResponse.redirect(new URL("/checkout/failure?error=Commande+introuvable", req.url));
  }

  // Contrôle d'accès : la commande doit appartenir à l'utilisateur connecté.
  if (order.email !== email.trim().toLowerCase()) {
    return NextResponse.redirect(
      new URL("/checkout/failure?error=" + encodeURIComponent("این سفارش متعلق به شما نیست."), req.url),
    );
  }

  if (order.statut === "paye") {
    // Déjà payé, rediriger vers succès
    return NextResponse.redirect(new URL(`/checkout/success/${order.ref}`, req.url));
  }

  // Marquer comme payé
  await marquerPaye(order.ref, verification.paymentRef ? "gateway" : undefined, verification.paymentRef);

  // Enregistrer les achats
  for (const line of order.lines) {
    await enregistrerAchat(order.email, line.type, line.slug);
  }

  // Vider le panier
  const cartId = req.cookies.get("cart_id")?.value;
  if (cartId) await clearCart(cartId);

  // اطلاع‌رسانی خرید (فاکتور مشتری / پیامک تأیید + گزارش مدیر) — هرگز
  // خطا نمی‌دهد و شکستش جریان پرداخت را نمی‌شکند.
  await notifierAchatReussi(order);

  // Rediriger vers la page de succès
  return NextResponse.redirect(new URL(`/checkout/success/${order.ref}`, req.url));
}
