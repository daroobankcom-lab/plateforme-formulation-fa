import { NextRequest, NextResponse } from "next/server";
import { creerJeton } from "@/lib/auth";
import { sansSecret, verifierCompte } from "@/lib/users";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { ipClient, reinitialiser, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

// Message volontairement identique pour « e-mail inconnu » et « mot de passe
// faux » : ne pas révéler quels comptes existent.
const REFUS = { error: "ایمیل یا رمز عبور نادرست است." };

export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const email = typeof body.email === "string" ? body.email.trim().toLowerCase() : "";
  const password = typeof body.password === "string" ? body.password : "";

  // Anti force brute, DEUX compteurs complémentaires :
  //   1. par adresse IP (limite le balayage depuis une même machine) ;
  //   2. par compte visé — clé sur l'e-mail SEUL, volontairement SANS l'IP :
  //      sinon un attaquant qui fait tourner ses adresses IP (botnet,
  //      x-forwarded-for falsifié) contournerait la protection. C'est ce
  //      deuxième compteur qui arrête réellement le « credential stuffing ».
  const parIp = tentative("login", ipClient(req.headers));
  if (!parIp.ok) {
    return NextResponse.json(REFUS, {
      status: 429,
      headers: { "Retry-After": String(Math.max(1, parIp.reessayerDans)), ...enTetesPrives() },
    });
  }
  const parCompte = tentative("login", "compte:" + (email || "-"));
  if (!parCompte.ok) {
    return NextResponse.json(REFUS, {
      status: 429,
      headers: { "Retry-After": String(Math.max(1, parCompte.reessayerDans)), ...enTetesPrives() },
    });
  }

  const compte = await verifierCompte(email, password);
  if (!compte) return NextResponse.json(REFUS, { status: 401, headers: enTetesPrives() });

  // Succès : remise à zéro des compteurs pour ne pas pénaliser l'utilisateur.
  reinitialiser("login", ipClient(req.headers));
  reinitialiser("login", "compte:" + (email || "-"));

  const token = creerJeton(compte.email);
  const res = NextResponse.json(
    // Le jeton reste dans le cookie HttpOnly : il n'est plus renvoyé dans le
    // corps de la réponse (où du JavaScript aurait pu le lire).
    { success: true, user: sansSecret(compte) },
    { headers: enTetesPrives() },
  );
  res.cookies.set("auth_token", token, {
    path: "/",
    maxAge: 60 * 60 * 24 * 30,
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
  });
  return res;
}
