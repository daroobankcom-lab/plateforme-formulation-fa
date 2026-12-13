#!/usr/bin/env node
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import ts from "typescript";
import { fileURLToPath } from "node:url";

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const source = fs.readFileSync(path.join(repoRoot, "lib/payment.ts"), "utf8");
const compiled = ts.transpileModule(source, {
  compilerOptions: { module: ts.ModuleKind.ES2022, target: ts.ScriptTarget.ES2022 },
}).outputText;
const payment = await import(
  "data:text/javascript;base64," + Buffer.from(compiled, "utf8").toString("base64")
);

const envKeys = [
  "NODE_ENV", "PAYMENT_MODE", "NEXT_PUBLIC_SITE_URL",
  "ZARINPAL_MERCHANT_ID", "ZARINPAL_SANDBOX", "IDPAY_API_KEY", "IDPAY_SANDBOX",
];
const previousEnv = Object.fromEntries(envKeys.map((key) => [key, process.env[key]]));
const originalFetch = globalThis.fetch;
const order = {
  ref: "ORD-2026-00123-A1B2",
  email: "buyer@example.test",
  total: 125000,
  statut: "en_attente",
  lines: [{ titre: "کتاب آزمایشی", prix: 125000, quantity: 1 }],
};

function env(values) {
  for (const key of envKeys) delete process.env[key];
  Object.assign(process.env, values);
}
function fakeResponse(body, ok = true) {
  return { ok, status: ok ? 200 : 502, json: async () => body };
}

let assertions = 0;
function check(condition, message) {
  assert.ok(condition, message);
  assertions += 1;
}

try {
  // Production must never accept demo as a payment method.
  env({ NODE_ENV: "production", PAYMENT_MODE: "demo", NEXT_PUBLIC_SITE_URL: "https://zibology.ir" });
  check(payment.paiementDisponible().ok === false, "production demo must be disabled");

  // A real provider without its server credential is unavailable.
  env({ NODE_ENV: "production", PAYMENT_MODE: "zarinpal", NEXT_PUBLIC_SITE_URL: "https://zibology.ir" });
  check(payment.paiementDisponible().ok === false, "Zarinpal without merchant ID must be unavailable");

  // Even valid sandbox credentials must never be allowed in production.
  env({
    NODE_ENV: "production",
    PAYMENT_MODE: "zarinpal",
    NEXT_PUBLIC_SITE_URL: "https://zibology.ir",
    ZARINPAL_MERCHANT_ID: "test-merchant",
    ZARINPAL_SANDBOX: "true",
  });
  check(payment.paiementDisponible().ok === false, "Zarinpal sandbox must be blocked in production");
  env({
    NODE_ENV: "production",
    PAYMENT_MODE: "idpay",
    NEXT_PUBLIC_SITE_URL: "https://zibology.ir",
    IDPAY_API_KEY: "test-key",
    IDPAY_SANDBOX: "true",
  });
  check(payment.paiementDisponible().ok === false, "IDPay sandbox must be blocked in production");

  // Development may use only sandbox gateways, never real merchant credentials.
  env({
    NODE_ENV: "development",
    PAYMENT_MODE: "zarinpal",
    NEXT_PUBLIC_SITE_URL: "https://zibology.ir",
    ZARINPAL_MERCHANT_ID: "live-merchant",
    ZARINPAL_SANDBOX: "false",
  });
  check(payment.paiementDisponible().ok === false, "live Zarinpal must be blocked outside production");
  env({
    NODE_ENV: "development",
    PAYMENT_MODE: "idpay",
    NEXT_PUBLIC_SITE_URL: "https://zibology.ir",
    IDPAY_API_KEY: "live-key",
    IDPAY_SANDBOX: "false",
  });
  check(payment.paiementDisponible().ok === false, "live IDPay must be blocked outside production");

  // HTTPS is required in production so callbacks cannot leak over plain HTTP.
  env({
    NODE_ENV: "production",
    PAYMENT_MODE: "zarinpal",
    NEXT_PUBLIC_SITE_URL: "http://zibology.ir",
    ZARINPAL_MERCHANT_ID: "test-merchant",
  });
  check(payment.paiementDisponible().ok === false, "production HTTP callback URL must be rejected");

  // Zarinpal request: amount is converted Toman -> Rial and callback is order-bound.
  env({
    NODE_ENV: "development",
    PAYMENT_MODE: "zarinpal",
    NEXT_PUBLIC_SITE_URL: "https://zibology.ir",
    ZARINPAL_MERCHANT_ID: "test-merchant",
    ZARINPAL_SANDBOX: "true",
  });
  let capturedUrl = "";
  let capturedInit = null;
  globalThis.fetch = async (url, init) => {
    capturedUrl = String(url);
    capturedInit = init;
    return fakeResponse({ data: { code: 100, authority: "AUTH-TEST-1" } });
  };
  const zpStart = await payment.initierPaiement(order);
  check(zpStart.ok && zpStart.paymentRef === "AUTH-TEST-1", "Zarinpal request should return authority");
  check(capturedUrl === "https://sandbox.zarinpal.com/pg/v4/payment/request.json", "sandbox request endpoint");
  const zpRequest = JSON.parse(capturedInit.body);
  check(zpRequest.amount === 1250000, "Zarinpal amount must be in Rial");
  check(zpRequest.currency === "IRR", "Zarinpal currency must be explicit");
  check(zpRequest.callback_url.includes("ref=" + encodeURIComponent(order.ref)), "callback must be bound to order reference");
  check(zpStart.redirectUrl === "https://sandbox.zarinpal.com/pg/StartPay/AUTH-TEST-1", "sandbox gateway URL must be trusted");

  // Wrong Authority must be rejected before making a verification request.
  let verifyCalls = 0;
  globalThis.fetch = async (url, init) => {
    verifyCalls += 1;
    capturedUrl = String(url);
    capturedInit = init;
    return fakeResponse({ data: { code: 100, ref_id: 778899 } });
  };
  const zpOrder = { ...order, paymentProvider: "zarinpal", paymentRef: "AUTH-TEST-1" };
  const mismatch = await payment.verifierPaiement(zpOrder, {
    ref: order.ref, Status: "OK", Authority: "ATTACKER-AUTH",
  });
  check(!mismatch.ok && verifyCalls === 0, "mismatched Authority must not call gateway verification");

  // Correct Authority is verified server-to-server with the same amount.
  const zpVerified = await payment.verifierPaiement(zpOrder, {
    ref: order.ref, Status: "OK", Authority: "AUTH-TEST-1",
  });
  check(zpVerified.ok && zpVerified.paymentRef === "778899", "Zarinpal verified payment reference");
  const verifyBody = JSON.parse(capturedInit.body);
  check(verifyBody.amount === 1250000 && verifyBody.authority === "AUTH-TEST-1", "verify must use the original Rial amount and authority");

  // Zarinpal 101 means this exact authority was verified earlier; it is safe
  // to accept only after the saved authority matched the callback.
  globalThis.fetch = async () => fakeResponse({ data: { code: 101, ref_id: 778899 } });
  const zpRepeated = await payment.verifierPaiement(zpOrder, {
    ref: order.ref, Status: "OK", Authority: "AUTH-TEST-1",
  });
  check(zpRepeated.ok, "Zarinpal repeated verification code 101 must be idempotent");

  // IDPay request uses the configured secret only in the server request headers.
  env({
    NODE_ENV: "development",
    PAYMENT_MODE: "idpay",
    NEXT_PUBLIC_SITE_URL: "https://zibology.ir",
    IDPAY_API_KEY: "server-only-test-key",
    IDPAY_SANDBOX: "true",
  });
  globalThis.fetch = async (url, init) => {
    capturedUrl = String(url);
    capturedInit = init;
    return fakeResponse({ id: "IDPAY-123", link: "https://idpay.ir/p/IDPAY-123" });
  };
  const idpayStart = await payment.initierPaiement(order);
  check(idpayStart.ok && idpayStart.paymentRef === "IDPAY-123", "IDPay request should return payment ID");
  check(idpayStart.redirectUrl === "https://idpay.ir/p/IDPAY-123", "IDPay redirect must be HTTPS");
  check(capturedUrl === "https://api.idpay.ir/v1.1/payment", "IDPay request endpoint");
  const idpayRequest = JSON.parse(capturedInit.body);
  check(idpayRequest.amount === 1250000 && idpayRequest.order_id === order.ref, "IDPay request amount and order ID");
  check(capturedInit.headers["X-API-KEY"] === "server-only-test-key", "IDPay key must be server-side header");
  check(capturedInit.headers["X-SANDBOX"] === "1", "IDPay sandbox header");

  // IDPay verification must match both saved payment ID and order identity.
  const idpayOrder = { ...order, paymentProvider: "idpay", paymentRef: "IDPAY-123" };
  globalThis.fetch = async (url, init) => {
    capturedUrl = String(url);
    capturedInit = init;
    return fakeResponse({ status: 100, id: "IDPAY-123", order_id: order.ref, amount: 1250000, track_id: 998877 });
  };
  const idpayVerified = await payment.verifierPaiement(idpayOrder, {
    ref: order.ref, id: "IDPAY-123", order_id: order.ref,
  });
  check(idpayVerified.ok && idpayVerified.paymentRef === "998877", "IDPay server verification");
  check(capturedUrl === "https://api.idpay.ir/v1.1/payment/verify", "IDPay verify endpoint");

  globalThis.fetch = async () => fakeResponse({ status: 100, id: "IDPAY-123", order_id: order.ref, amount: 1250001 });
  const wrongAmount = await payment.verifierPaiement(idpayOrder, {
    ref: order.ref, id: "IDPAY-123", order_id: order.ref,
  });
  check(!wrongAmount.ok, "IDPay amount mismatch must not grant access");

  globalThis.fetch = async () => fakeResponse({ status: 100, id: "IDPAY-OTHER", order_id: order.ref, amount: 1250000 });
  const wrongResponseId = await payment.verifierPaiement(idpayOrder, {
    ref: order.ref, id: "IDPAY-123", order_id: order.ref,
  });
  check(!wrongResponseId.ok, "IDPay verify response ID mismatch must not grant access");

  globalThis.fetch = async () => fakeResponse({ status: 101, id: "IDPAY-123", order_id: order.ref, amount: 1250000, track_id: 998877 });
  const repeatedIdpay = await payment.verifierPaiement(idpayOrder, {
    ref: order.ref, id: "IDPAY-123", order_id: order.ref,
  });
  check(repeatedIdpay.ok, "IDPay repeated verified status 101 must be idempotent");

  globalThis.fetch = async () => fakeResponse({ status: 200, id: "IDPAY-123", order_id: order.ref, amount: 1250000 });
  const failedPayment = await payment.verifierPaiement(idpayOrder, {
    ref: order.ref, id: "IDPAY-123", order_id: order.ref,
  });
  check(!failedPayment.ok, "failed IDPay status must not grant access");

  // Never accept the wrong order or a callback reference that was not saved.
  const wrongId = await payment.verifierPaiement(idpayOrder, {
    ref: order.ref, id: "IDPAY-OTHER", order_id: order.ref,
  });
  check(!wrongId.ok, "mismatched IDPay transaction ID must be rejected");

  console.log(`✔ tests-payment-pipeline: ${assertions} assertions passed`);
} finally {
  globalThis.fetch = originalFetch;
  for (const key of envKeys) {
    if (previousEnv[key] === undefined) delete process.env[key];
    else process.env[key] = previousEnv[key];
  }
}
