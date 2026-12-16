// lib/purchase.ts — ثبت خرید (حالت نمایشی : تأیید فوری، بدون پرداخت واقعی)
// قیمت همیشه سمت سرور از کاتالوگ خوانده می‌شود — هرگز از مرورگر.
//
// مهاجرت 2026-11 : data/purchases.json → جدول achats. یکتاییِ «یک خرید
// پرداخت‌شده به‌ازای (ایمیل، نوع، اسلاگ)» حالا با ایندکس یکتای جزئی
// (partial unique index) تضمین می‌شود — دو کلیک یا دو درخواست هم‌زمان
// فقط یک ردیف می‌سازند.
import crypto from "node:crypto";
import { query, avecTransaction } from "./db";
import { lireCoursParSlug, lireLivre, titreAffichage, type Cours, type Livre } from "./catalog";
import { trouverFormation } from "./formations-en-ligne";
import type { TypeProduit } from "./cart";

export type Achat = {
  id: string;
  ref: string;
  email: string;
  type: TypeProduit;
  slug: string;
  titre: string;
  montant: number;
  statut: "paye" | "rembourse";
  createdAt: string;
};

function enAchat(ligne: { doc: unknown }): Achat | null {
  const a = ligne.doc;
  return a && typeof a === "object" && typeof (a as Achat).id === "string" ? (a as Achat) : null;
}

export async function lireAchats(): Promise<Achat[]> {
  const lignes = await query<{ doc: unknown }>("SELECT doc FROM achats");
  return lignes.map(enAchat).filter((a): a is Achat => a !== null);
}

export async function achatsDe(email: string): Promise<Achat[]> {
  const cible = (email || "").trim().toLowerCase();
  const lignes = await query<{ doc: unknown }>(
    "SELECT doc FROM achats WHERE email = $1 AND statut = 'paye' ORDER BY doc->>'createdAt' DESC",
    [cible],
  );
  return lignes.map(enAchat).filter((a): a is Achat => a !== null);
}

export async function possede(email: string, type: TypeProduit, slug: string): Promise<boolean> {
  const cible = (email || "").trim().toLowerCase();
  const lignes = await query(
    "SELECT 1 FROM achats WHERE email = $1 AND type = $2 AND slug = $3 AND statut = 'paye' LIMIT 1",
    [cible, type, slug],
  );
  return lignes.length > 0;
}

/** خرید را ثبت می‌کند؛ اگر قبلاً خریداری شده باشد همان رکورد قبلی برمی‌گردد. */
export async function enregistrerAchat(
  email: string,
  type: TypeProduit,
  slug: string,
): Promise<Achat | null> {
  const cible = email.trim().toLowerCase();

  // Prix et titre sont résolus AVANT l'écriture, depuis le catalogue :
  // jamais depuis ce que le navigateur envoie.
  let titre = "";
  let montant = 0;
  if (type === "book") {
    const livre = lireLivre(slug);
    if (!livre || !livre.publie) return null;
    slug = livre.slug;
    // Le titre enregistré est le titre affiché au client (titreAffichage) :
    // c'est celui de la fiche, du panier et de la commande. Le titre officiel
    // de l'édition reste porté par le catalogue et les manifestes d'intégrité.
    titre = titreAffichage(livre);
    montant = livre.prix ?? 0;
  } else if (type === "formation") {
    const formation = trouverFormation(slug);
    if (!formation) return null;
    titre = formation.titre;
    montant = formation.prix;
  } else {
    const cours = lireCoursParSlug(slug);
    if (!cours) return null;
    titre = cours.titre;
    montant = cours.prix;
  }

  // Cycle « lire → vérifier → écrire » en une seule transaction : un double
  // clic ou deux requêtes simultanées ne créent plus qu'un seul achat
  // (l'index unique partiel achats_uniques_payes en est le garde-fou final).
  return avecTransaction(async (client) => {
    const existant = await client.query(
      "SELECT doc FROM achats WHERE email = $1 AND type = $2 AND slug = $3 AND statut = 'paye' FOR UPDATE",
      [cible, type, slug],
    );
    if (existant.rows.length) return existant.rows[0].doc as Achat;

    const achat: Achat = {
      // شناسهٔ تصادفیِ رمزنگارانه : Date.now+Math.random قابل پیش‌بینی است.
      id: "ach_" + crypto.randomBytes(9).toString("hex"),
      // Les achats utilisent le préfixe ACH- : ils ne peuvent pas être
      // confondus avec les références de commande ORD-.
      ref: "ACH-" + new Date().getFullYear() + "-" + Date.now().toString(36).toUpperCase(),
      email: cible,
      type,
      slug,
      titre,
      montant,
      statut: "paye",
      createdAt: new Date().toISOString(),
    };
    const achatInserte = await client.query(
      "INSERT INTO achats (id, email, type, slug, statut, doc) VALUES ($1, $2, $3, $4, $5, $6) " +
        "ON CONFLICT DO NOTHING RETURNING doc",
      [achat.id, achat.email, achat.type, achat.slug, achat.statut, achat],
    );
    // دو درخواست هم‌زمان: یکی درج می‌کند، دیگری به ایندکس یکتا می‌خورد و
    // هیچ ردیفی تحویل نمی‌گیرد — در آن صورت ردیفِ برنده را می‌خوانیم تا
    // هر دو پاسخ «همان» مرجع واقعی را برگردانند (نه مرجع محلیِ خودشان).
    if (achatInserte.rows.length) return achatInserte.rows[0].doc as Achat;
    const relitu = await client.query(
      "SELECT doc FROM achats WHERE email = $1 AND type = $2 AND slug = $3 AND statut = 'paye'",
      [cible, type, slug],
    );
    if (relitu.rows.length) return relitu.rows[0].doc as Achat;
    return achat;
  });
}

export async function statistiques() {
  const payes = (await lireAchats()).filter((a) => a.statut === "paye");
  return {
    nombre: payes.length,
    ca: payes.reduce((s, a) => s + (a.montant || 0), 0),
    livres: payes.filter((a) => a.type === "book").length,
    cours: payes.filter((a) => a.type === "course").length,
    formations: payes.filter((a) => a.type === "formation").length,
  };
}

export async function ventesParSlug(type: TypeProduit): Promise<Record<string, number>> {
  const comptes: Record<string, number> = {};
  const lignes = await query<{ doc: unknown }>("SELECT doc FROM achats WHERE type = $1", [type]);
  for (const ligne of lignes) {
    const a = enAchat(ligne);
    if (!a || a.statut !== "paye") continue;
    comptes[a.slug] = (comptes[a.slug] || 0) + 1;
  }
  return comptes;
}
