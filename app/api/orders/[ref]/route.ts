import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { lireOrder } from "@/lib/orders";
import { enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ ref: string }> };

/* GET /api/orders/[ref] — lire une commande */
export async function GET(req: NextRequest, { params }: Props) {
  const { ref } = await params;
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json({ error: "غیرمجاز" }, { status: 401 });
  }

  const order = lireOrder(ref);
  if (!order || order.email !== email.trim().toLowerCase()) {
    return NextResponse.json({ error: "سفارش یافت نشد." }, { status: 404 });
  }

  return NextResponse.json(order, { headers: enTetesPrives() });
}
