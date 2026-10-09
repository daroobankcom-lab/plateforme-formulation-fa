import { NextRequest, NextResponse } from "next/server";
import { creerJeton } from "@/lib/auth";
import { creerCompte, sansSecret, trouverCompte } from "@/lib/users";

export const dynamic = "force-dynamic";

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => ({}));
  const name = typeof body?.name === "string" ? body.name.trim() : "";
  const email = typeof body?.email === "string" ? body.email.trim().toLowerCase() : "";
  const password = typeof body?.password === "string" ? body.password : "";

  if (!email || !email.includes("@")) {
    return NextResponse.json({ error: "لطفاً یک ایمیل معتبر وارد کنید." }, { status: 400 });
  }
  if (password.length < 8) {
    return NextResponse.json({ error: "رمز عبور باید حداقل ۸ کاراکتر باشد." }, { status: 400 });
  }
  if (trouverCompte(email)) {
    return NextResponse.json({ error: "این ایمیل قبلاً ثبت شده است." }, { status: 409 });
  }

  const compte = creerCompte(name, email, password);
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
