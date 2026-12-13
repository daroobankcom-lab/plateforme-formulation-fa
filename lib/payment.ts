// lib/payment.ts — درگاه پرداخت امن (Zarinpal v4 / IDPay v1.1)
import type { Order } from "./orders";

export type PaymentResult = {
  ok: boolean;
  provider: string;
  redirectUrl?: string;
  paymentRef?: string;
  error?: string;
};

export type PaymentVerification = {
  ok: boolean;
  paymentRef?: string;
  error?: string;
};

const MESSAGE_INACTIF =
  "درگاه پرداخت آنلاین برای این محیط پیکربندی نشده است. سفارش ثبت یا تأیید نشد و سبد خرید شما محفوظ مانده است.";

type JsonObject = Record<string, unknown>;

function objectValue(value: unknown): JsonObject | null {
  return value !== null && typeof value === "object" && !Array.isArray(value)
    ? (value as JsonObject)
    : null;
}

function production(): boolean {
  return process.env.NODE_ENV === "production";
}

function mode(): string {
  return (process.env.PAYMENT_MODE || "demo").trim().toLowerCase();
}

function siteUrl(): URL {
  const raw = (process.env.NEXT_PUBLIC_SITE_URL || "https://zibology.ir").trim();
  const url = new URL(raw);
  if (production() && url.protocol !== "https:") {
    throw new Error("A HTTPS NEXT_PUBLIC_SITE_URL is required for live payments.");
  }
  return url;
}

function callbackUrl(orderRef: string): string {
  const url = new URL("/api/payment/callback", siteUrl());
  url.searchParams.set("ref", orderRef);
  return url.toString();
}

/** Catalog prices are stored in Toman; both configured Iranian gateways receive Rial. */
function amountInRial(order: Order): number {
  const toman = Number(order.total);
  if (!Number.isSafeInteger(toman) || toman <= 0 || !Number.isSafeInteger(toman * 10)) {
    throw new Error("Invalid order amount.");
  }
  return toman * 10;
}

function zarinpalSandbox(): boolean {
  return /^(1|true|yes)$/i.test(process.env.ZARINPAL_SANDBOX || "false");
}

function idpaySandbox(): boolean {
  return /^(1|true|yes)$/i.test(process.env.IDPAY_SANDBOX || "false");
}

function zarinpalApiBase(): string {
  return zarinpalSandbox()
    ? "https://sandbox.zarinpal.com/pg/v4/payment"
    : "https://api.zarinpal.com/pg/v4/payment";
}

function zarinpalStartPay(authority: string): string {
  const host = zarinpalSandbox() ? "https://sandbox.zarinpal.com" : "https://www.zarinpal.com";
  return `${host}/pg/StartPay/${encodeURIComponent(authority)}`;
}

function idpayHeaders(): Record<string, string> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    Accept: "application/json",
    "X-API-KEY": process.env.IDPAY_API_KEY || "",
  };
  if (idpaySandbox()) headers["X-SANDBOX"] = "1";
  return headers;
}

async function postJson(
  url: string,
  body: JsonObject,
  headers: Record<string, string> = {},
): Promise<JsonObject | null> {
  const response = await fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json",
      ...headers,
    },
    body: JSON.stringify(body),
    cache: "no-store",
    signal: AbortSignal.timeout(15_000),
  });
  const result = objectValue(await response.json().catch(() => null));
  if (!response.ok || !result) return null;
  return result;
}

function providerAvailability(provider: string): { ok: boolean; provider: string; erreur?: string } {
  // Live credentials are never used from development; only sandbox may run there.
  if (!production() && (
    provider === "zarinpal" && !zarinpalSandbox() ||
    provider === "idpay" && !idpaySandbox()
  )) {
    return { ok: false, provider, erreur: MESSAGE_INACTIF };
  }
  // A production deployment must never collect test/sandbox payments.
  if (production() && (
    provider === "zarinpal" && zarinpalSandbox() ||
    provider === "idpay" && idpaySandbox()
  )) {
    return { ok: false, provider, erreur: MESSAGE_INACTIF };
  }

  if (provider === "zarinpal" && process.env.ZARINPAL_MERCHANT_ID?.trim()) {
    try {
      siteUrl();
      return { ok: true, provider };
    } catch {
      return { ok: false, provider, erreur: MESSAGE_INACTIF };
    }
  }
  if (provider === "idpay" && process.env.IDPAY_API_KEY?.trim()) {
    try {
      siteUrl();
      return { ok: true, provider };
    } catch {
      return { ok: false, provider, erreur: MESSAGE_INACTIF };
    }
  }
  return { ok: false, provider, erreur: MESSAGE_INACTIF };
}

/**
 * A payment provider is considered available only when its required server
 * credential exists. Demo can never grant access in a production runtime.
 */
export function paiementDisponible(): { ok: boolean; provider: string; erreur?: string } {
  const selected = mode();
  if (selected === "demo") {
    return production()
      ? { ok: false, provider: "inactif", erreur: MESSAGE_INACTIF }
      : { ok: true, provider: "demo" };
  }
  if (selected === "zarinpal" || selected === "idpay") {
    return providerAvailability(selected);
  }
  return { ok: false, provider: selected || "inactif", erreur: MESSAGE_INACTIF };
}

async function initierZarinpal(order: Order): Promise<PaymentResult> {
  const merchantId = process.env.ZARINPAL_MERCHANT_ID?.trim();
  if (!merchantId) return { ok: false, provider: "zarinpal", error: MESSAGE_INACTIF };

  const response = await postJson(`${zarinpalApiBase()}/request.json`, {
    merchant_id: merchantId,
    amount: amountInRial(order),
    currency: "IRR",
    description: `خرید ${order.lines.map((line) => line.titre).join("، ").slice(0, 180)}`,
    callback_url: callbackUrl(order.ref),
    metadata: { email: order.email, order_id: order.ref },
  });
  const data = objectValue(response?.data);
  const authority = typeof data?.authority === "string" ? data.authority : "";
  if (Number(data?.code) !== 100 || !authority) {
    return { ok: false, provider: "zarinpal", error: "درخواست ایجاد پرداخت در زرین‌پال ناموفق بود. سفارش پرداخت‌نشده باقی ماند." };
  }
  return {
    ok: true,
    provider: "zarinpal",
    paymentRef: authority,
    redirectUrl: zarinpalStartPay(authority),
  };
}

async function initierIdpay(order: Order): Promise<PaymentResult> {
  const apiKey = process.env.IDPAY_API_KEY?.trim();
  if (!apiKey) return { ok: false, provider: "idpay", error: MESSAGE_INACTIF };

  const response = await postJson("https://api.idpay.ir/v1.1/payment", {
    order_id: order.ref,
    amount: amountInRial(order),
    name: order.email,
    mail: order.email,
    desc: `خرید ${order.lines.map((line) => line.titre).join("، ").slice(0, 180)}`,
    callback: callbackUrl(order.ref),
  }, idpayHeaders());
  const id = typeof response?.id === "string" ? response.id : "";
  const link = typeof response?.link === "string" ? response.link : "";
  if (!id || !link || !/^https:\/\//i.test(link)) {
    return { ok: false, provider: "idpay", error: "درخواست ایجاد پرداخت در IDPay ناموفق بود. سفارش پرداخت‌نشده باقی ماند." };
  }
  return { ok: true, provider: "idpay", paymentRef: id, redirectUrl: link };
}

/** Initiate a payment with the explicitly selected and configured provider. */
export async function initierPaiement(order: Order): Promise<PaymentResult> {
  const available = paiementDisponible();
  if (!available.ok) {
    return { ok: false, provider: available.provider, error: available.erreur || MESSAGE_INACTIF };
  }

  try {
    if (available.provider === "demo") {
      return {
        ok: true,
        provider: "demo",
        paymentRef: "DEMO-" + Date.now(),
      };
    }
    if (available.provider === "zarinpal") return await initierZarinpal(order);
    if (available.provider === "idpay") return await initierIdpay(order);
    return { ok: false, provider: available.provider, error: MESSAGE_INACTIF };
  } catch {
    // No provider exception, credential, or upstream payload is exposed to clients.
    return { ok: false, provider: available.provider, error: "ارتباط با درگاه پرداخت برقرار نشد. سفارش تأیید نشد؛ سبد خرید شما محفوظ است." };
  }
}

/**
 * Verify a gateway callback server-to-server. Browser query parameters alone
 * can never mark an order paid: the saved provider reference must match and
 * the gateway must confirm the same server-side order amount.
 */
export async function verifierPaiement(
  order: Order,
  query: Record<string, string>,
): Promise<PaymentVerification> {
  try {
    if (mode() === "demo" || !production() && mode() !== "zarinpal" && mode() !== "idpay") {
      return { ok: false, error: MESSAGE_INACTIF };
    }

    if (order.statut !== "en_attente" || !order.paymentProvider || !order.paymentRef) {
      return { ok: false, error: "اطلاعات پرداخت این سفارش معتبر نیست." };
    }

    if (order.paymentProvider === "zarinpal") {
      const authority = query.Authority || "";
      if (!authority || authority !== order.paymentRef || (query.Status || "").toUpperCase() !== "OK") {
        return { ok: false, error: "بازگشت زرین‌پال با سفارش مطابقت ندارد." };
      }
      const merchantId = process.env.ZARINPAL_MERCHANT_ID?.trim();
      if (!merchantId) return { ok: false, error: MESSAGE_INACTIF };

      const response = await postJson(`${zarinpalApiBase()}/verify.json`, {
        merchant_id: merchantId,
        amount: amountInRial(order),
        authority,
      });
      const data = objectValue(response?.data);
      const code = Number(data?.code);
      if (code !== 100 && code !== 101) {
        return { ok: false, error: "زرین‌پال پرداخت این سفارش را تأیید نکرد." };
      }
      const reference = data?.ref_id;
      return { ok: true, paymentRef: reference === undefined ? authority : String(reference) };
    }

    if (order.paymentProvider === "idpay") {
      const id = query.id || "";
      if (!id || id !== order.paymentRef) {
        return { ok: false, error: "شناسهٔ بازگشت IDPay با سفارش مطابقت ندارد." };
      }
      if (query.order_id && query.order_id !== order.ref) {
        return { ok: false, error: "شمارهٔ سفارش بازگشتی IDPay معتبر نیست." };
      }
      const apiKey = process.env.IDPAY_API_KEY?.trim();
      if (!apiKey) return { ok: false, error: MESSAGE_INACTIF };

      const response = await postJson("https://api.idpay.ir/v1.1/payment/verify", {
        id,
        order_id: order.ref,
      }, idpayHeaders());
      const status = Number(response?.status);
      if (status !== 100 && status !== 101) {
        return { ok: false, error: "IDPay پرداخت این سفارش را تأیید نکرد." };
      }
      // Require all identity and amount fields from the server-side verify response.
      // Status 101 is accepted only as a repeat verification of this same payment.
      if (String(response?.id ?? "") !== id) {
        return { ok: false, error: "شناسهٔ تراکنش تأییدشده توسط IDPay مطابقت ندارد." };
      }
      if (String(response?.order_id ?? "") !== order.ref) {
        return { ok: false, error: "شمارهٔ سفارش تأییدشده توسط IDPay مطابقت ندارد." };
      }
      if (!Number.isSafeInteger(Number(response?.amount)) || Number(response?.amount) !== amountInRial(order)) {
        return { ok: false, error: "مبلغ تأییدشده توسط IDPay با مبلغ سفارش مطابقت ندارد." };
      }
      const reference = response?.track_id ?? response?.payment_id ?? id;
      return { ok: true, paymentRef: String(reference) };
    }

    return { ok: false, error: MESSAGE_INACTIF };
  } catch {
    return { ok: false, error: "اعتبارسنجی پرداخت انجام نشد. هیچ دسترسی‌ای فعال نشده است." };
  }
}
