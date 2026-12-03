// lib/payment.ts — لایهٔ پرداخت انتزاعی
// حالت‌ها: demo (تأیید فوری — فقط محیط توسعه) یا درگاه واقعی (Zarinpal/IDPay/…)
import type { Order } from "./orders";

export type PaymentResult = {
  ok: boolean;
  provider: string;
  redirectUrl?: string;
  paymentRef?: string;
  error?: string;
};

/**
 * پیام یکسانِ «درگاه هنوز فعال نیست» — دوستانه، بدون افشای جزئیات فنی،
 * با تأکید بر حفظ سبد خرید (خواست مدیر ۲۰۲۶-۱۲ : «بگه فلان سفارش قابل
 * پردازش نمی‌شود، سبد خرید شما محفوظ است» — کاربر همان صفحهٔ سبد بماند).
 */
const MESSAGE_INACTIF =
  "پرداخت آنلاین هنوز فعال نشده است — این سفارش فعلاً قابل پردازش نیست. " +
  "سبد خرید شما محفوظ است؛ پس از اتصال درگاه پرداخت می‌توانید همین خرید را کامل کنید.";

/**
 * محیط اجرا. روی سرور واقعی (NODE_ENV=production) حالت دمو مطلقاً غیرفعال
 * است — حتی اگر PAYMENT_MODE=demo در .env فراموش شده باشد، خریدِ بدون
 * پرداخت ممکن نیست.
 *
 * رفع حفرهٔ ۲۰۲۶-۱۲ : «به‌صورت رایگان در تمام دوره‌ها/کتاب‌ها می‌شد شرکت
 * کرد — تکمیل خرید دمو فوراً موفق می‌شد و دسترسی می‌داد.» حالا:
 *   · production → demo همیشه رد؛ درگاه واقعی تا پیاده‌سازی، رد.
 *   · development (لوکال) → demo برای تست‌های محلی می‌ماند.
 */
function estProduction(): boolean {
  return process.env.NODE_ENV === "production";
}

/**
 * آیا پرداخت در این محیط امکان‌پذیر است؟ — checkout پیش از «ثبت سفارش»
 * این را می‌پرسد تا وقتی درگاهی نیست، سفارشی هم ثبت نشود، سبد دست‌نخورده
 * بماند و پیام روشن به کاربر برسد (نه صفحهٔ «خرید موفق»).
 */
export function paiementDisponible(): { ok: boolean; provider: string; erreur?: string } {
  const mode = (process.env.PAYMENT_MODE || "demo").trim().toLowerCase();

  if (mode === "demo") {
    if (estProduction()) return { ok: false, provider: "inactif", erreur: MESSAGE_INACTIF };
    return { ok: true, provider: "demo" };
  }

  // درگاه واقعی (Zarinpal/IDPay/NextPay…) — تا پیاده‌سازی و پیکربندی، فعال نیست.
  return { ok: false, provider: mode, erreur: MESSAGE_INACTIF };
}

/**
 * Initialise le paiement.
 * - mode "demo" (développement uniquement) : confirmation immédiate.
 * - mode réel : retourne une URL de redirection vers la passerelle.
 * Sur production, le mode démo est toujours refusé (voir paiementDisponible).
 */
export function initierPaiement(order: Order): PaymentResult {
  const dispo = paiementDisponible();
  if (!dispo.ok) {
    return { ok: false, provider: dispo.provider, error: dispo.erreur };
  }

  if (dispo.provider === "demo") {
    // Mode démo : validation immédiate (tests locaux uniquement)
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
    provider: dispo.provider,
    error: MESSAGE_INACTIF,
  };
}

/**
 * Vérifie le retour de la passerelle après paiement.
 *
 * ⚠ حفرهٔ دوم (بسته شد) : en production on ne fait JAMAIS confiance aux
 * paramètres d'URL sans signature de la passerelle. Le mode démo « confiance
 * au query » (un simple ?ref=… pouvait marquer une commande payée) n'existe
 * désormais qu'en développement.
 */
export function verifierPaiement(query: Record<string, string>): { ok: boolean; orderRef?: string; paymentRef?: string; error?: string } {
  const mode = (process.env.PAYMENT_MODE || "demo").trim().toLowerCase();

  if (mode === "demo") {
    if (estProduction()) {
      // Server réel : aucun paiement n'a pu être initié en démo — refus absolu.
      return { ok: false, error: MESSAGE_INACTIF };
    }
    // Développement : on fait confiance au query param (tests locaux).
    const orderRef = query.ref || query.order;
    if (!orderRef) return { ok: false, error: "Référence de commande manquante." };
    return { ok: true, orderRef, paymentRef: "DEMO-" + Date.now() };
  }

  // Mode réel : vérifier la signature de la passerelle
  return { ok: false, error: "Vérification de passerelle non implémentée." };
}
