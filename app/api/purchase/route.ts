import { NextResponse } from "next/server";
import { enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

/**
 * Legacy direct-purchase endpoint retired.
 *
 * It used to write a paid purchase row without a verified payment. All book
 * and course sales now have to use /api/cart -> /api/checkout -> a verified
 * gateway callback. Keep this route as an explicit 410 to fail safely for
 * old clients rather than silently granting access.
 */
export async function POST() {
  return NextResponse.json(
    {
      error: "این مسیر خرید مستقیم غیرفعال شده است. محصول را به سبد خرید اضافه کنید و از مسیر پرداخت امن اقدام کنید.",
      code: "PURCHASE_ENDPOINT_RETIRED",
      redirect: "/cart",
    },
    { status: 410, headers: enTetesPrives() },
  );
}
