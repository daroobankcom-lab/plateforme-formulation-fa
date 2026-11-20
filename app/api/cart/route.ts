import { NextRequest, NextResponse } from "next/server";
import { getCart, addToCart, removeFromCart, clearCart, computeCartLines, createCart, type TypeProduit } from "@/lib/cart";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

function refusLimite(secondes: number) {
  return NextResponse.json(
    { error: "تلاش‌های زیادی انجام شد. کمی بعد دوباره امتحان کنید." },
    { status: 429, headers: { "Retry-After": String(Math.max(1, secondes)), ...enTetesPrives() } },
  );
}

/* GET /api/cart — lire le panier */
export async function GET(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const limite = tentative("cart", ipClient(req.headers));
  if (!limite.ok) return refusLimite(limite.reessayerDans);

  const cartId = req.cookies.get("cart_id")?.value;
  const cart = await getCart(cartId);
  if (!cart) {
    return NextResponse.json({ lines: [], total: 0, count: 0 }, { headers: enTetesPrives() });
  }
  const { lines, total, count } = computeCartLines(cart);
  return NextResponse.json({ lines, total, count }, { headers: enTetesPrives() });
}

/* POST /api/cart — ajouter au panier */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const limite = tentative("cart", ipClient(req.headers));
  if (!limite.ok) return refusLimite(limite.reessayerDans);

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const type: TypeProduit | null =
    body?.type === "book" || body?.type === "course" || body?.type === "formation"
      ? body.type
      : null;
  const slug = typeof body?.slug === "string" ? body.slug.trim() : "";

  if (!type || !slug) {
    return NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }

  let cartId = req.cookies.get("cart_id")?.value;
  let cart = cartId ? await getCart(cartId) : null;

  if (!cartId || !cart) {
    cart = await createCart();
    cartId = cart.id;
  }

  // `cartId` est une chaîne définie à ce stade (soit relue du cookie, soit
  // tout juste créée) : plus besoin de forcer le type avec `!`.
  const updated = await addToCart(cartId, type, slug);

  if (!updated) {
    return NextResponse.json({ error: "این محصول در دسترس نیست." }, { status: 404, headers: enTetesPrives() });
  }

  const { lines, total, count } = computeCartLines(updated);
  const res = NextResponse.json({ ok: true, lines, total, count }, { headers: enTetesPrives() });
  res.cookies.set("cart_id", cartId, {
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
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const limite = tentative("cart", ipClient(req.headers));
  if (!limite.ok) return refusLimite(limite.reessayerDans);

  const cartId = req.cookies.get("cart_id")?.value;
  const cart = await getCart(cartId);
  if (!cart || !cartId) {
    return NextResponse.json({ error: "سبد خالی است." }, { status: 404, headers: enTetesPrives() });
  }

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const type: TypeProduit | null =
    body?.type === "book" || body?.type === "course" || body?.type === "formation"
      ? body.type
      : null;
  const slug = typeof body?.slug === "string" ? body.slug.trim() : "";

  const updated = type && slug ? await removeFromCart(cartId, type, slug) : await clearCart(cartId);

  if (!updated) {
    return NextResponse.json({ error: "سبد یافت نشد." }, { status: 404, headers: enTetesPrives() });
  }

  const { lines, total, count } = computeCartLines(updated);
  return NextResponse.json({ ok: true, lines, total, count }, { headers: enTetesPrives() });
}
