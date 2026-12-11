import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { getCart, computeCartLines, clearCart } from "@/lib/cart";
import { creerOrder } from "@/lib/orders";
import { initierPaiement, paiementDisponible } from "@/lib/payment";
import { enregistrerAchat } from "@/lib/purchase";
import { trouverCompte, profilComplet } from "@/lib/users";
import { notifierAchatReussi } from "@/lib/notifications-achat";
import { appliquerLimiteGlobale, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

/* POST /api/checkout — créer une commande depuis le panier */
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

  // گارد قیمت : کتابی که فیلد قیمتش حذف شده (مثلاً «پوست حساس و قرمزی»)
  // نباید با مبلغ صفر ثبت شود — سفارشِ صفر یعنی دسترسی رایگان، و این
  // دقیقاً همان چیزی است که نباید رخ دهد. پیام روشن + سبد دست‌نخورده.
  const sansPrix = lines.filter((l) => l.type === "book" && !(l.prix > 0));
  if (sansPrix.length > 0) {
    return NextResponse.json(
      {
        error:
          "قیمت این کتاب هنوز اعلام نشده است؛ سفارش با مبلغ صفر ثبت نمی‌شود. " +
          "برای اطلاع از زمان عرضه با پشتیبانی تماس بگیرید. سبد خرید شما محفوظ است.",
        sansPrix: sansPrix.map((l) => l.slug),
      },
      { status: 409, headers: enTetesPrives() },
    );
  }

  // گیتِ پروفایل (خواست مدیر ۲۰۲۶-۱۲) : پیش از ثبت سفارش، پروفایل باید
  // کامل باشد — نام و نام خانوادگی (برای گواهینامه)، کد ملی و تأییدِ
  // کانالِ مقابل (ایمیل برای حساب‌های پیامکی، موبایل برای حساب‌های ایمیلی).
  // سبد خرید دست‌نخورده می‌ماند و کاربر به تکمیل پروفایل هدایت می‌شود.
  try {
    const compte = await trouverCompte(email);
    // ادمین معاف است — گیت پروفایل مخصوص خریدِ دانشجوهاست.
    if (!compte || (compte.role !== "admin" && !profilComplet(compte))) {
      return NextResponse.json(
        {
          error:
            "برای تکمیل خرید، ابتدا پروفایل خود را کامل کنید: نام و نام خانوادگی، کد ملی و تأیید ایمیل/شمارهٔ تماس.",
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

  try {
    // درگاه پرداخت فعال نیست؟ پیش از «ثبت سفارش» رد می‌شود : سفارشی ثبت
    // نمی‌شود، سبد و حساب دست‌نخورده می‌مانند و کاربر با پیام روشن همان
    // صفحهٔ سبد می‌ماند (نه صفحهٔ «خرید موفق»). تا اتصال درگاه واقعی —
    // روی production حالت دمو مطلقاً غیرفعال است (lib/payment.ts).
    const disponibilite = paiementDisponible();
    if (!disponibilite.ok) {
      return NextResponse.json(
        { error: disponibilite.erreur || "پرداخت آنلاین فعلاً فعال نیست." },
        { status: 503, headers: enTetesPrives() },
      );
    }

    // Créer la commande
    const order = await creerOrder(email, lines, total);

    // Initier le paiement
    const payment = initierPaiement(order);

    if (!payment.ok) {
      return NextResponse.json(
        { error: payment.error || "خطا در پردازش پرداخت." },
        { status: 500, headers: enTetesPrives() },
      );
    }

    // Mode démo (فقط محیط توسعه — روی production هرگز به اینجا نمی‌رسد) :
    // marquer comme payé immédiatement et enregistrer les achats
    if (payment.provider === "demo") {
      const { marquerPaye } = await import("@/lib/orders");
      await marquerPaye(order.ref, payment.provider, payment.paymentRef);

      // Enregistrer chaque article comme achat (pour compatibilité avec l'ancien système).
      // Chaque achat est idempotent (index unique partiel) : en cas d'échec
      // partiel, la commande reste payée et un nouvel essai ne duplique rien.
      for (const line of lines) {
        await enregistrerAchat(email, line.type, line.slug);
      }

      // Vider le panier (cartId est vérifié non nul ci-dessus)
      if (cartId) await clearCart(cartId);

      // اطلاع‌رسانی خرید (فاکتور/پیامک + گزارش مدیر) — هرگز خطا نمی‌دهد.
      await notifierAchatReussi(order);

      // Rediriger vers la page de succès
      return NextResponse.json(
        { ok: true, redirect: `/checkout/success/${order.ref}` },
        { headers: enTetesPrives() },
      );
    }

    // Mode réel : rediriger vers la passerelle
    if (payment.redirectUrl) {
      return NextResponse.json({ ok: true, redirect: payment.redirectUrl }, { headers: enTetesPrives() });
    }

    return NextResponse.json(
      { error: "Configuration de paiement invalide." },
      { status: 500, headers: enTetesPrives() },
    );
  } catch (e) {
    // Avant : une exception ici renvoyait la page d'erreur HTML par défaut de
    // Next (format incohérent avec le reste de l'API, détails internes visibles).
    // Désormais : JSON homogène + détail uniquement dans le log serveur.
    console.error(
      "[api/checkout] خطا در ثبت سفارش/خرید :",
      e instanceof Error ? e.message : e,
    );
    return NextResponse.json(
      { error: "خطا در پردازش پرداخت؛ سفارش شما ثبت نشد. دوباره تلاش کنید یا با پشتیبانی تماس بگیرید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}
