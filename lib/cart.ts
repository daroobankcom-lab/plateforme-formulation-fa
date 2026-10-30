// lib/cart.ts — سبد خرید سمت سرور با کوکی امضاشده
// قیمت همیشه از کاتالوگ خوانده می‌شود، هرگز از مرورگر.
//
// Audit 2026-10 : toutes les mutations passent par `modifierJson`, qui lit
// une copie fraîche puis écrit de façon ATOMIQUE (fichier temporaire +
// renommage). Auparavant un arrêt brutal pendant `writeFileSync` laissait
// un carts.json tronqué et le panier était perdu.
import crypto from "node:crypto";
import { lireJson, modifierJson } from "./store";
import { lireLivre, lireCoursParSlug, type Livre, type Cours } from "./catalog";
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

const FICHIER = "carts.json";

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

function lireCarts(): Record<string, Cart> {
  return lireJson<Record<string, Cart>>(FICHIER, {});
}

export function getCart(cartId: string | undefined | null): Cart | null {
  const id = verifierCartId(cartId);
  if (!id) return null;
  const carts = lireCarts();
  return carts[id] || null;
}

export function createCart(): Cart {
  const fullId = genererCartId();
  const id = verifierCartId(fullId); // Extraire l'ID sans signature
  if (!id) throw new Error("Impossible de créer un cart ID valide");

  const cart: Cart = {
    id: fullId, // Stocker l'ID complet dans l'objet
    items: [],
    createdAt: new Date().toISOString(),
    updatedAt: new Date().toISOString(),
  };

  modifierJson<Record<string, Cart>>(FICHIER, {}, (carts) => {
    carts[id] = cart; // Utiliser l'ID sans signature comme clé
    return carts;
  });

  return cart;
}

export function addToCart(cartId: string, type: TypeProduit, slug: string): Cart | null {
  const id = verifierCartId(cartId);
  if (!id) return null;

  // Vérifier que le produit existe
  if (type === "book") {
    const livre = lireLivre(slug);
    if (!livre || !livre.publie) return null;
  } else if (type === "formation") {
    if (!trouverFormation(slug)) return null;
  } else {
    const cours = lireCoursParSlug(slug);
    if (!cours) return null;
  }

  let misAJour: Cart | null = null;

  modifierJson<Record<string, Cart>>(FICHIER, {}, (carts) => {
    const cart = carts[id];
    if (!cart) return carts;
    const existing = cart.items.find((i) => i.type === type && i.slug === slug);
    if (existing) {
      existing.quantity += 1;
    } else {
      cart.items.push({ type, slug, quantity: 1 });
    }
    cart.updatedAt = new Date().toISOString();
    carts[id] = cart;
    misAJour = cart;
    return carts;
  });

  return misAJour;
}

export function removeFromCart(cartId: string, type: TypeProduit, slug: string): Cart | null {
  const id = verifierCartId(cartId);
  if (!id) return null;

  let misAJour: Cart | null = null;

  modifierJson<Record<string, Cart>>(FICHIER, {}, (carts) => {
    const cart = carts[id];
    if (!cart) return carts;
    cart.items = cart.items.filter((i) => !(i.type === type && i.slug === slug));
    cart.updatedAt = new Date().toISOString();
    carts[id] = cart;
    misAJour = cart;
    return carts;
  });

  return misAJour;
}

export function clearCart(cartId: string): Cart | null {
  const id = verifierCartId(cartId);
  if (!id) return null;

  let misAJour: Cart | null = null;

  modifierJson<Record<string, Cart>>(FICHIER, {}, (carts) => {
    const cart = carts[id];
    if (!cart) return carts;
    cart.items = [];
    cart.updatedAt = new Date().toISOString();
    carts[id] = cart;
    misAJour = cart;
    return carts;
  });

  return misAJour;
}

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
        titre: livre.titre,
        sousTitre: livre.sousTitre,
        prix: livre.prix,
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
