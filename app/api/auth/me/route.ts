import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { sansSecret, trouverCompte } from "@/lib/users";
import { enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) return NextResponse.json({ error: "وارد نشده‌اید.", authenticated: false }, { status: 401 });

  const compte = await trouverCompte(email);
  if (!compte) return NextResponse.json({ error: "وارد نشده‌اید.", authenticated: false }, { status: 401 });

  return NextResponse.json({ user: sansSecret(compte), authenticated: true }, { headers: enTetesPrives() });
}
