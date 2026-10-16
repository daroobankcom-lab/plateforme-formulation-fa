import { NextRequest, NextResponse } from "next/server";
import { getCart, addToCart, removeFromCart, clearCart, computeCartLines, createCart } from "@/lib/cart";

export const dynamic = "force-dynamic";

/* GET /api/cart — lire le panier */
export async function GET(req: NextRequest) {
  const cartId = req.cookies.get("cart_id")?.value;
  const cart = getCart(cartId);
  if (!cart) {
    return NextResponse.json({ lines: [], total: 0, count: 0 });
  }
  const { lines, total, count } = computeCartLines(cart);
  return NextResponse.json({ lines, total, count });
}

/* POST /api/cart — ajouter au panier */
export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const type = body?.type === "book" || body?.type === "course" ? body.type : null;
  const slug = typeof body?.slug === "string" ? body.slug.trim() : "";
  if (!type || !slug) {
    return NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400 });
  }

  let cartId = req.cookies.get("cart_id")?.value;
  let cart = getCart(cartId);
  if (!cart) {
    cart = createCart();
    cartId = cart.id;
  }

  const updated = addToCart(cartId!, type, slug);
  if (!updated) {
    return NextResponse.json({ error: "این محصول در دسترس نیست." }, { status: 404 });
  }

  const { lines, total, count } = computeCartLines(updated);
  const res = NextResponse.json({ ok: true, lines, total, count });
  res.cookies.set("cart_id", cartId!, {
    httpOnly: true,
    secure: process.env.NODE_ENV === "production",
    sameSite: "lax",
    maxAge: 30 * 24 * 3600,
    path: "/",
  });
  return res;
}

/* DELETE /api/cart — retirer un article */
export async function DELETE(req: NextRequest) {
  const cartId = req.cookies.get("cart_id")?.value;
  const cart = getCart(cartId);
  if (!cart) {
    return NextResponse.json({ error: "سبد خالی است." }, { status: 404 });
  }

  const body = await req.json().catch(() => ({}));
  const type = body?.type === "book" || body?.type === "course" ? body.type : null;
  const slug = typeof body?.slug === "string" ? body.slug.trim() : "";

  let updated;
  if (type && slug) {
    updated = removeFromCart(cartId!, type, slug);
  } else {
    updated = clearCart(cartId!);
  }

  if (!updated) {
    return NextResponse.json({ error: "سبد یافت نشد." }, { status: 404 });
  }

  const { lines, total, count } = computeCartLines(updated);
  return NextResponse.json({ ok: true, lines, total, count });
}
