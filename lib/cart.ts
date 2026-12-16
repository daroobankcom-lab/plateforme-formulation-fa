// lib/cart.ts — سبد خرید سمت سرور با کوکی امضاشده (PostgreSQL — جدول paniers)
// قیمت همیشه از کاتالوگ خوانده می‌شود، هرگز از مرورگر.
//
// مهاجرت 2026-11 : data/carts.json → جدول paniers. کلید ردیف همان شناسهٔ
// بدون امضای سبد است؛ شیء کامل در jsonb «doc» می‌ماند. تغییرات هر سبد در
// تراکنش با SELECT ... FOR UPDATE انجام می‌شود — معادل اتمیکِ «modifierJson»
// قدیمی، ولی بین چند فرایند هم درست کار می‌کند.
import crypto from "node:crypto";
import { query, avecTransaction } from "./db";
import { lireLivre, lireCoursParSlug, titreAffichage, type Livre, type Cours } from "./catalog";
import { trouverFormation } from "./formations-en-ligne";

/**
 * Types de produits vendables.
 * `formation` = les vingt formations en ligne (§ /online-cosmetic-formulation-courses),
 * vendues comme n'importe quel produit : le prix vient de la même source que la
 * page, jamais du navigateur.
 */
export type TypeProduit = "book" | "course" | "formation";

export type CartItem = {
  type: TypeProduit;
  slug: string;
  quantity: number;
};

export type Cart = {
  id: string;
  items: CartItem[];
  createdAt: string;
  updatedAt: string;
};

function secret(): string {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 32) {
    throw new Error("AUTH_SECRET missing or too short (32+ characters). Set it in .env");
  }
  return s;
}

function signature(payload: string): string {
  return crypto.createHmac("sha256", secret()).update("cart:" + payload).digest("base64url");
}

function genererCartId(): string {
  const id = "cart_" + crypto.randomBytes(16).toString("hex");
  const sig = signature(id);
  return id + "." + sig;
}

function verifierCartId(cartId: string | undefined | null): string | null {
  if (!cartId) return null;
  const parts = cartId.split(".");
  if (parts.length !== 2) return null;
  const [id, sig] = parts;
  const attendue = signature(id);
  if (attendue.length !== sig.length) return null;
  if (!crypto.timingSafeEqual(Buffer.from(attendue), Buffer.from(sig))) return null;
  return id;
}

export async function getCart(cartId: string | undefined | null): Promise<Cart | null> {
  const id = verifierCartId(cartId);
  if (!id) return null;
  const lignes = await query<{ doc: Cart }>("SELECT doc FROM paniers WHERE id = $1", [id]);
  return lignes.length ? lignes[0].doc : null;
}

export async function createCart(): Promise<Cart> {
  const fullId = genererCartId();
  const id = verifierCartId(fullId); // Extraire l'ID sans signature
  if (!id) throw new Error("Impossible de créer un cart ID valide");

  const cart: Cart = {
    id: fullId, // Stocker l'ID complet dans l'objet
    items: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
  };

  await query("INSERT INTO paniers (id, doc) VALUES ($1, $2)", [id, cart]);
  return cart;
}

export async function addToCart(
  cartId: string,
  type: TypeProduit,
  slug: string,
): Promise<Cart | null> {
  const id = verifierCartId(cartId);
  if (!id) return null;

  // Vérifier que le produit existe
  if (type === "book") {
    const livre = lireLivre(slug);
    if (!livre || !livre.publie) return null;
    // کتاب بدون قیمت معتبر (عدد صحیح و مثبت) قابل پرداخت نیست. افزودن به سبد
    // را از همین ابتدا رد کن تا کاربر در checkout با «قیمت نامعتبر» گیر نیفتد
    // و هیچ سفارشِ صفر-تومانی ساخته نشود.
    if (!Number.isSafeInteger(livre.prix) || (livre.prix as number) <= 0) return null;
  } else if (type === "formation") {
    if (!trouverFormation(slug)) return null;
  } else {
    const cours = lireCoursParSlug(slug);
    if (!cours) return null;
  }

  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM paniers WHERE id = $1 FOR UPDATE", [id]);
    if (!r.rows.length) return null;
    const cart = r.rows[0].doc as Cart;
    const existing = cart.items.find((i) => i.type === type && i.slug === slug);
    if (existing) {
      existing.quantity += 1;
    } else {
      cart.items.push({ type, slug, quantity: 1 });
    }
    cart.updatedAt = new Date().toISOString();
    await client.query("UPDATE paniers SET doc = $2 WHERE id = $1", [id, cart]);
    return cart;
  });
}

export async function removeFromCart(
  cartId: string,
  type: TypeProduit,
  slug: string,
): Promise<Cart | null> {
  const id = verifierCartId(cartId);
  if (!id) return null;

  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM paniers WHERE id = $1 FOR UPDATE", [id]);
    if (!r.rows.length) return null;
    const cart = r.rows[0].doc as Cart;
    cart.items = cart.items.filter((i) => !(i.type === type && i.slug === slug));
    cart.updatedAt = new Date().toISOString();
    await client.query("UPDATE paniers SET doc = $2 WHERE id = $1", [id, cart]);
    return cart;
  });
}

export async function clearCart(cartId: string): Promise<Cart | null> {
  const id = verifierCartId(cartId);
  if (!id) return null;

  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM paniers WHERE id = $1 FOR UPDATE", [id]);
    if (!r.rows.length) return null;
    const cart = r.rows[0].doc as Cart;
    cart.items = [];
    cart.updatedAt = new Date().toISOString();
    await client.query("UPDATE paniers SET doc = $2 WHERE id = $1", [id, cart]);
    return cart;
  });
}

/**
 * Lignes affichées au client (سبد خرید, checkout, récapitulatif, paiement).
 *
 * `titre` y est le **titre affiché** (`titreAffichage` quand il existe) : c'est
 * le titre que le client voit sur la fiche, le panier, la commande, la page de
 * succès, la facture et la description envoyée à la passerelle. Le titre
 * officiel de l'édition reste porté par `livre.titre` et les manifestes
 * d'intégrité.
 */
export type CartLine = {
  type: TypeProduit;
  slug: string;
  quantity: number;
  titre: string;
  sousTitre: string;
  prix: number;
  couleur: string;
  image?: string | null;
};

export function computeCartLines(cart: Cart): { lines: CartLine[]; total: number; count: number } {
  const lines: CartLine[] = [];
  for (const item of cart.items) {
    if (item.type === "book") {
      const livre = lireLivre(item.slug);
      if (!livre || !livre.publie) continue;
      lines.push({
        type: "book",
        slug: item.slug,
        quantity: item.quantity,
        titre: titreAffichage(livre),
        sousTitre: livre.sousTitre,
        prix: livre.prix ?? 0,
        couleur: livre.couleur,
        image: livre.couverture,
      });
    } else if (item.type === "formation") {
      const formation = trouverFormation(item.slug);
      if (!formation) continue;
      lines.push({
        type: "formation",
        slug: formation.slug,
        quantity: item.quantity,
        titre: formation.titre,
        sousTitre: formation.sousTitre,
        prix: formation.prix,
        couleur: "pin",
      });
    } else {
      const cours = lireCoursParSlug(item.slug);
      if (!cours) continue;
      lines.push({
        type: "course",
        slug: item.slug,
        quantity: item.quantity,
        titre: cours.titre,
        sousTitre: cours.sousTitre,
        prix: cours.prix,
        couleur: cours.couleur,
      });
    }
  }
  const total = lines.reduce((sum, l) => sum + l.prix * l.quantity, 0);
  const count = lines.reduce((sum, l) => sum + l.quantity, 0);
  return { lines, total, count };
}

export function getCartId(): string {
  return genererCartId();
}
