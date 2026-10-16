// lib/orders.ts — مدیریت سفارشات
import crypto from "node:crypto";
import { lireJson, ecrireJson } from "./store";
import type { CartLine } from "./cart";

export type OrderLine = {
  type: "book" | "course";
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

function lireOrders(): Order[] {
  return lireJson<Order[]>("orders.json", []);
}

function ecrireOrders(liste: Order[]): void {
  ecrireJson("orders.json", liste);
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

export function creerOrder(email: string, lines: CartLine[], total: number): Order {
  const liste = lireOrders();
  const ref = "ORD-" + new Date().getFullYear() + "-" + String(liste.length + 1).padStart(5, "0");
  const order: Order = {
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
  ecrireOrders(liste);
  return order;
}

export function marquerPaye(ref: string, provider?: string, paymentRef?: string): Order | null {
  const liste = lireOrders();
  const order = liste.find((o) => o.ref === ref);
  if (!order) return null;
  order.statut = "paye";
  order.paidAt = new Date().toISOString();
  if (provider) order.paymentProvider = provider;
  if (paymentRef) order.paymentRef = paymentRef;
  ecrireOrders(liste);
  return order;
}

export function statistiquesOrders() {
  const payes = lireOrders().filter((o) => o.statut === "paye");
  return {
    nombre: payes.length,
    ca: payes.reduce((s, o) => s + (o.total || 0), 0),
    livres: payes.reduce((s, o) => s + o.lines.filter((l) => l.type === "book").reduce((a, l) => a + l.quantity, 0), 0),
    cours: payes.reduce((s, o) => s + o.lines.filter((l) => l.type === "course").reduce((a, l) => a + l.quantity, 0), 0),
  };
}
