import { NextRequest, NextResponse } from "next/server";
import { creerJeton } from "@/lib/auth";
import { sansSecret, verifierCompte } from "@/lib/users";

export const dynamic = "force-dynamic";

const REFUS = { error: "ایمیل یا رمز عبور نادرست است." };

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const email = typeof body?.email === "string" ? body.email.trim().toLowerCase() : "";
  const password = typeof body?.password === "string" ? body.password : "";

  const compte = verifierCompte(email, password);
  if (!compte) return NextResponse.json(REFUS, { status: 401 });

  const token = creerJeton(compte.email);
  const res = NextResponse.json({ success: true, user: sansSecret(compte), token });
  res.cookies.set("auth_token", token, {
    path: "/",
    maxAge: 60 * 60 * 24 * 30,
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
  });
  return res;
}
