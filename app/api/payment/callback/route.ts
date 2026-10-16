import { NextRequest, NextResponse } from "next/server";
import { verifierPaiement } from "@/lib/payment";
import { marquerPaye, lireOrder } from "@/lib/orders";
import { enregistrerAchat } from "@/lib/purchase";
import { clearCart } from "@/lib/cart";

export const dynamic = "force-dynamic";

/* GET /api/payment/callback — retour de la passerelle de paiement */
export async function GET(req: NextRequest) {
  const query = Object.fromEntries(req.nextUrl.searchParams.entries());
  const verification = verifierPaiement(query);

  if (!verification.ok || !verification.orderRef) {
    return NextResponse.redirect(new URL("/checkout/echec?error=" + encodeURIComponent(verification.error || "Paiement échoué"), req.url));
  }

  const order = lireOrder(verification.orderRef);
  if (!order) {
    return NextResponse.redirect(new URL("/checkout/echec?error=Commande+introuvable", req.url));
  }

  if (order.statut === "paye") {
    // Déjà payé, rediriger vers succès
    return NextResponse.redirect(new URL(`/checkout/succes/${order.ref}`, req.url));
  }

  // Marquer comme payé
  marquerPaye(order.ref, verification.paymentRef ? "gateway" : undefined, verification.paymentRef);

  // Enregistrer les achats
  for (const line of order.lines) {
    enregistrerAchat(order.email, line.type, line.slug);
  }

  // Vider le panier
  const cartId = req.cookies.get("cart_id")?.value;
  if (cartId) clearCart(cartId);

  // Rediriger vers la page de succès
  return NextResponse.redirect(new URL(`/checkout/succes/${order.ref}`, req.url));
}
