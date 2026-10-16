// lib/payment.ts — لایهٔ پرداخت انتزاعی
// حالت‌ها: demo (تأیید فوری) یا in reales (Zarinpal/IDPay/NextPay)
import type { Order } from "./orders";

export type PaymentResult = {
  ok: boolean;
  provider: string;
  redirectUrl?: string;
  paymentRef?: string;
  error?: string;
};

/**
 * Initialise le paiement.
 * - mode "demo" : confirmation immédiate, pas de redirection.
 * - mode réel : retourne une URL de redirection vers la passerelle.
 */
export function initierPaiement(order: Order): PaymentResult {
  const mode = (process.env.PAYMENT_MODE || "demo").trim().toLowerCase();

  if (mode === "demo") {
    // Mode démo : validation immédiate
    return {
      ok: true,
      provider: "demo",
      paymentRef: "DEMO-" + Date.now(),
    };
  }

  // Mode réel : Zarinpal, IDPay, etc.
  // À implémenter selon la passerelle choisie
  return {
    ok: false,
    provider: mode,
    error: "Passerelle de paiement non configurée. Utilisez PAYMENT_MODE=demo ou configurez une passerelle réelle.",
  };
}

/**
 * Vérifie le retour de la passerelle après paiement.
 */
export function verifierPaiement(query: Record<string, string>): { ok: boolean; orderRef?: string; paymentRef?: string; error?: string } {
  const mode = (process.env.PAYMENT_MODE || "demo").trim().toLowerCase();

  if (mode === "demo") {
    // Mode démo : on fait confiance au query param
    const orderRef = query.ref || query.order;
    if (!orderRef) return { ok: false, error: "Référence de commande manquante." };
    return { ok: true, orderRef, paymentRef: "DEMO-" + Date.now() };
  }

  // Mode réel : vérifier la signature de la passerelle
  return { ok: false, error: "Vérification de passerelle non implémentée." };
}
