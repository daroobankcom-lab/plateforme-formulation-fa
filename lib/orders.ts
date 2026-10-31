// lib/orders.ts — مدیریت سفارشات
//
// Audit 2026-10 :
//  • écritures ATOMIQUES via `modifierJson` (plus de fichier tronqué) ;
//  • références de commande non devinables : avant, `ORD-2026-00001`…,
//    `ORD-2026-00002`… permettaient d'énumérer les commandes d'un simple
//    coup de boucle. Un suffixe aléatoire est ajouté ;
//  • le compteur est dérivé du plus grand numéro existant : supprimer une
//    commande ne peut plus produire deux références identiques.
import crypto from "node:crypto";
import { lireJson, modifierJson } from "./store";
import type { CartLine, TypeProduit } from "./cart";

export type OrderLine = {
  type: TypeProduit;
  slug: string;
  titre: string;
  sousTitre: string;
  prix: number;
  quantity: number;
};

export type Order = {
  id: string;
  ref: string;
  email: string;
  lines: OrderLine[];
  total: number;
  statut: "en_attente" | "paye" | "echoue" | "rembourse";
  paymentProvider?: string;
  paymentRef?: string;
  createdAt: string;
  paidAt?: string;
};

const FICHIER = "orders.json";

function lireOrders(): Order[] {
  return lireJson<Order[]>(FICHIER, []);
}

export function lireOrder(ref: string): Order | null {
  return lireOrders().find((o) => o.ref === ref) || null;
}

export function ordersDe(email: string): Order[] {
  const cible = (email || "").trim().toLowerCase();
  return lireOrders()
    .filter((o) => o.email === cible)
    .sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
}

/** Prochain numéro de commande, dérivé du plus grand déjà utilisé. */
function prochainNumero(liste: Order[], annee: number): number {
  const prefixe = `ORD-${annee}-`;
  let max = 0;
  for (const o of liste) {
    const m = /^ORD-(\d{4})-(\d+)/.exec(o.ref || "");
    if (!m) continue;
    if (Number(m[1]) !== annee) continue;
    const n = Number(m[2]);
    if (Number.isFinite(n) && n > max) max = n;
  }
  return max + 1;
}

export function creerOrder(email: string, lines: CartLine[], total: number): Order {
  const annee = new Date().getFullYear();
  let order: Order | null = null;

  modifierJson<Order[]>(FICHIER, [], (liste) => {
    const numero = prochainNumero(liste, annee);
    // Suffixe aléatoire : la référence n'est plus énumérable.
    const ref = `ORD-${annee}-${String(numero).padStart(5, "0")}-${crypto
      .randomBytes(2)
      .toString("hex")
      .toUpperCase()}`;
    order = {
      id: "ord_" + crypto.randomBytes(16).toString("hex"),
      ref,
      email: email.trim().toLowerCase(),
      lines: lines.map((l) => ({
        type: l.type,
        slug: l.slug,
        titre: l.titre,
        sousTitre: l.sousTitre,
        prix: l.prix,
        quantity: l.quantity,
      })),
      total,
      statut: "en_attente",
      createdAt: new Date().toISOString(),
    };
    liste.push(order);
    return liste;
  });

  if (!order) throw new Error("Impossible de créer la commande");
  return order;
}

export function marquerPaye(ref: string, provider?: string, paymentRef?: string): Order | null {
  let maj: Order | null = null;

  modifierJson<Order[]>(FICHIER, [], (liste) => {
    const order = liste.find((o) => o.ref === ref);
    if (!order) return liste;
    // Idempotent : rejouer un callback de passerelle ne duplique rien.
    order.statut = "paye";
    order.paidAt = order.paidAt || new Date().toISOString();
    if (provider) order.paymentProvider = provider;
    if (paymentRef) order.paymentRef = paymentRef;
    maj = order;
    return liste;
  });

  return maj;
}

export function statistiquesOrders() {
  const payes = lireOrders().filter((o) => o.statut === "paye");
  return {
    nombre: payes.length,
    ca: payes.reduce((s, o) => s + (o.total || 0), 0),
    livres: payes.reduce(
      (s, o) => s + o.lines.filter((l) => l.type === "book").reduce((a, l) => a + l.quantity, 0),
      0,
    ),
    cours: payes.reduce(
      (s, o) => s + o.lines.filter((l) => l.type === "course").reduce((a, l) => a + l.quantity, 0),
      0,
    ),
  };
}

/** Exporté pour les tests : nombre de commandes enregistrées. */
export function _nombreOrders(): number {
  return lireOrders().length;
}
