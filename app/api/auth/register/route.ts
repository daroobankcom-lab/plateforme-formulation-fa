import { NextRequest, NextResponse } from "next/server";
import { creerJeton } from "@/lib/auth";
import { creerCompte, sansSecret, trouverCompte } from "@/lib/users";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { ipClient, tentative } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

/** Mot de passe trop répandu — refusé même s'il respecte la longueur. */
const MOTS_DE_PASSE_FAIBLES = new Set([
  "password",
  "12345678",
  "123456789",
  "qwertyui",
  "azertyui",
  "11111111",
  "00000000",
  "iloveyou",
  "motdepasse",
]);

export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  // Limitation par adresse IP : empêche la création massive de comptes.
  const limite = tentative("register", ipClient(req.headers));
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شد. کمی بعد دوباره امتحان کنید." },
      {
        status: 429,
        headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() },
      },
    );
  }

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const name = typeof body.name === "string" ? body.name.trim().slice(0, 120) : "";
  const email = typeof body.email === "string" ? body.email.trim().toLowerCase().slice(0, 254) : "";
  const password = typeof body.password === "string" ? body.password : "";

  // Validation de l'e-mail : une forme simple mais stricte, et une longueur
  // bornée (un e-mail de 10 Mo n'a aucune raison d'être accepté).
  if (!email || email.length > 254 || !/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(email)) {
    return NextResponse.json(
      { error: "لطفاً یک ایمیل معتبر وارد کنید." },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // Politique de mot de passe renforcée : 10 caractères minimum (au lieu de 8),
  // avec au moins une lettre et un chiffre, et refus des classiques.
  if (password.length < 10) {
    return NextResponse.json(
      { error: "رمز عبور باید حداقل ۱۰ کاراکتر باشد." },
      { status: 400, headers: enTetesPrives() },
    );
  }
  if (password.length > 200) {
    return NextResponse.json(
      { error: "رمز عبور بسیار طولانی است." },
      { status: 400, headers: enTetesPrives() },
    );
  }
  if (!/[a-zA-Zآ-ی]/.test(password) || !/[0-9]/.test(password)) {
    return NextResponse.json(
      { error: "رمز عبور باید شامل حرف و عدد باشد." },
      { status: 400, headers: enTetesPrives() },
    );
  }
  if (MOTS_DE_PASSE_FAIBLES.has(password.toLowerCase())) {
    return NextResponse.json(
      { error: "این رمز عبور خیلی ساده است؛ رمز دیگری انتخاب کنید." },
      { status: 400, headers: enTetesPrives() },
    );
  }

  if (trouverCompte(email)) {
    return NextResponse.json(
      { error: "این ایمیل قبلاً ثبت شده است." },
      { status: 409, headers: enTetesPrives() },
    );
  }

  let compte;
  try {
    compte = creerCompte(name, email, password);
  } catch {
    // Course entre la vérification et l'écriture : compte déjà créé.
    return NextResponse.json(
      { error: "این ایمیل قبلاً ثبت شده است." },
      { status: 409, headers: enTetesPrives() },
    );
  }
  const token = creerJeton(compte.email);

  const res = NextResponse.json({ success: true, user: sansSecret(compte) }, { headers: enTetesPrives() });
  res.cookies.set("auth_token", token, {
    path: "/",
    maxAge: 60 * 60 * 24 * 30,
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
  });
  return res;
}
