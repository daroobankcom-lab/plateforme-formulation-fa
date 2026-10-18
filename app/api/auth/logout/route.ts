import { NextRequest, NextResponse } from "next/server";
import { revoquerJeton, NOM_COOKIE_ADMIN, revoquerJetonAdmin } from "@/lib/auth";
import { enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

/**
 * Déconnexion : le cookie est effacé ET le jeton est révoqué côté serveur.
 * Sans la révocation, un jeton copié restait utilisable pendant 30 jours
 * alors que l'utilisateur s'était déconnecté.
 */
export async function POST(req: NextRequest) {
  revoquerJeton(req.cookies.get("auth_token")?.value);

  // Si une session admin était présente sur ce navigateur, on la révoque aussi.
  revoquerJetonAdmin(req.cookies.get(NOM_COOKIE_ADMIN)?.value);

  const res = NextResponse.json({ success: true }, { headers: enTetesPrives() });
  res.cookies.set("auth_token", "", {
    path: "/",
    maxAge: 0,
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
  });
  return res;
}
