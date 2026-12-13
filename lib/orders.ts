// lib/orders.ts — مدیریت سفارشات (PostgreSQL — جدول commandes + compteurs)
//
// مهاجرت 2026-11 : data/orders.json → جدول commandes. بهبودهای audit 2026-10
// حفظ شده‌اند :
//  • نوشتن اتمیک — حالا با تراکنش واقعی ACID (به‌جای قفل فایل) ;
//  • مرجع سفارش غیرقابل حدس : پسوند تصادفی حفظ شده است ;
//  • شمارهٔ ترتیبی از جدول «compteurs» با افزایش اتمیک می‌آید — دیگر
//    «بیشینهٔ موجود + ۱» اسکن نمی‌شود و دو درخواست هم‌زمان هرگز شمارهٔ
//    یکسان نمی‌گیرند.
import crypto from "node:crypto";
import { query, avecTransaction } from "./db";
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

type LigneDoc = { doc: Order };

function enOrder(ligne: { doc: unknown }): Order | null {
  const o = ligne.doc;
  return o && typeof o === "object" && typeof (o as Order).ref === "string" ? (o as Order) : null;
}

async function lireOrders(): Promise<Order[]> {
  const lignes = await query<{ doc: unknown }>("SELECT doc FROM commandes");
  return lignes.map(enOrder).filter((o): o is Order => o !== null);
}

export async function lireOrder(ref: string): Promise<Order | null> {
  const lignes = await query<{ doc: unknown }>("SELECT doc FROM commandes WHERE ref = $1", [ref]);
  return lignes.length ? enOrder(lignes[0]) : null;
}

export async function ordersDe(email: string): Promise<Order[]> {
  const cible = (email || "").trim().toLowerCase();
  const lignes = await query<{ doc: unknown }>(
    "SELECT doc FROM commandes WHERE email = $1 ORDER BY doc->>'createdAt' DESC",
    [cible],
  );
  return lignes.map(enOrder).filter((o): o is Order => o !== null);
}

export async function creerOrder(email: string, lines: CartLine[], total: number): Promise<Order> {
  const annee = new Date().getFullYear();

  return avecTransaction(async (client) => {
    // شمارهٔ ترتیبی سال — افزایش اتمیک (به‌جای اسکن بیشینه).
    const compteur = await client.query(
      "INSERT INTO compteurs (annee, numero) VALUES ($1, 1) " +
        "ON CONFLICT (annee) DO UPDATE SET numero = compteurs.numero + 1 RETURNING numero",
      [annee],
    );
    const numero = Number(compteur.rows[0].numero);
    // Suffixe aléatoire : la référence n'est pas énumérable.
    const ref = `ORD-${annee}-${String(numero).padStart(5, "0")}-${crypto
      .randomBytes(2)
      .toString("hex")
      .toUpperCase()}`;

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
    await client.query("INSERT INTO commandes (ref, email, doc) VALUES ($1, $2, $3)", [
      order.ref,
      order.email,
      order,
    ]);
    return order;
  });
}

export async function marquerPaiementInitie(
  ref: string,
  provider: string,
  paymentRef: string,
): Promise<Order | null> {
  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM commandes WHERE ref = $1 FOR UPDATE", [ref]);
    if (!r.rows.length) return null;
    const order = r.rows[0].doc as Order;
    if (order.statut !== "en_attente" || !paymentRef) return null;
    order.paymentProvider = provider;
    order.paymentRef = paymentRef;
    await client.query("UPDATE commandes SET doc = $2 WHERE ref = $1", [ref, order]);
    return order;
  });
}

export async function marquerEchoue(ref: string): Promise<Order | null> {
  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM commandes WHERE ref = $1 FOR UPDATE", [ref]);
    if (!r.rows.length) return null;
    const order = r.rows[0].doc as Order;
    // Keep an already-paid order immutable; only pending orders can fail.
    if (order.statut === "paye") return order;
    if (order.statut !== "en_attente") return order;
    order.statut = "echoue";
    await client.query("UPDATE commandes SET doc = $2 WHERE ref = $1", [ref, order]);
    return order;
  });
}

export async function marquerPaye(
  ref: string,
  provider?: string,
  paymentRef?: string,
): Promise<Order | null> {
  return avecTransaction(async (client) => {
    const r = await client.query("SELECT doc FROM commandes WHERE ref = $1 FOR UPDATE", [ref]);
    if (!r.rows.length) return null;
    const order = r.rows[0].doc as Order;
    // Idempotent : un callback répété retourne le reçu déjà payé.
    if (order.statut === "paye") return order;
    // Refuser toute transition depuis « échoué » ou tout état inattendu.
    if (order.statut !== "en_attente") return null;
    if (provider) order.paymentProvider = provider;
    if (paymentRef) order.paymentRef = paymentRef;
    // Une commande réelle doit déjà porter la référence persistée du gateway.
    if (!order.paymentProvider || !order.paymentRef) return null;
    order.statut = "paye";
    order.paidAt = new Date().toISOString();
    await client.query("UPDATE commandes SET doc = $2 WHERE ref = $1", [ref, order]);
    return order;
  });
}

export async function statistiquesOrders() {
  const payes = (await lireOrders()).filter((o) => o.statut === "paye");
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
export async function _nombreOrders(): Promise<number> {
  const lignes = await query<{ n: string }>("SELECT COUNT(*)::text AS n FROM commandes");
  return Number(lignes[0]?.n || 0);
}
