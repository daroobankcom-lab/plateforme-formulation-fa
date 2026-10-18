// lib/http.ts — utilitaires HTTP partagés (audit sécurité 2026-10)
import { NextRequest, NextResponse } from "next/server";
import { ipClient, tentative } from "./rate-limit";

/**
 * Taille maximale acceptée pour un corps de requête JSON (64 Ko).
 * Sans cette limite, `req.json()` lit tout le corps en mémoire :
 * un client peut faire gonfler la mémoire du serveur à volonté.
 */
const TAILLE_MAX_CORPS = 64 * 1024;

export type CorpsLu = { ok: true; valeur: unknown } | { ok: false; reponse: NextResponse };

/**
 * Lit un corps JSON en bornant strictement sa taille.
 * Retourne `null` (et non `{}`) si le JSON est invalide, afin de distinguer
 * « corps absent/invalide » d'« objet vide ».
 */
export async function lireCorpsJson(req: NextRequest): Promise<CorpsLu> {
  const annonce = Number(req.headers.get("content-length") || 0);
  if (annonce > TAILLE_MAX_CORPS) {
    return {
      ok: false,
      reponse: NextResponse.json({ error: "درخواست بسیار بزرگ است." }, { status: 413 }),
    };
  }

  let texte: string;
  try {
    texte = await req.text();
  } catch {
    return {
      ok: false,
      reponse: NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400 }),
    };
  }

  if (Buffer.byteLength(texte, "utf8") > TAILLE_MAX_CORPS) {
    return {
      ok: false,
      reponse: NextResponse.json({ error: "درخواست بسیار بزرگ است." }, { status: 413 }),
    };
  }

  if (!texte.trim()) return { ok: true, valeur: {} };

  try {
    return { ok: true, valeur: JSON.parse(texte) as unknown };
  } catch {
    return {
      ok: false,
      reponse: NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400 }),
    };
  }
}

/** Filet global : limite toutes les routes API, quelle que soit l'adresse IP. */
export function appliquerLimiteGlobale(req: NextRequest): NextResponse | null {
  const r = tentative("global", ipClient(req.headers));
  if (r.ok) return null;
  return NextResponse.json(
    { error: "درخواست‌های زیادی ارسال شده است. کمی بعد دوباره امتحان کنید." },
    { status: 429, headers: { "Retry-After": String(Math.max(1, r.reessayerDans)) } },
  );
}

/** En-têtes de cache pour les réponses privées (jamais mises en cache). */
export function enTetesPrives(): Record<string, string> {
  return { "Cache-Control": "private, no-store, max-age=0" };
}
