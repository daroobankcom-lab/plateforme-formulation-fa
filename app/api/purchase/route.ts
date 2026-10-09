import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { enregistrerAchat } from "@/lib/purchase";
import { toman } from "@/lib/store";

export const dynamic = "force-dynamic";

/* POST /api/purchase — ثبت خرید (کتاب یا دوره) برای کاربر واردشده.
   حالت نمایشی: تأیید فوری بدون پرداخت واقعی. قیمت فقط سمت سرور خوانده می‌شود. */
export async function POST(req: NextRequest) {
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json({ error: "برای خرید ابتدا وارد شوید." }, { status: 401 });
  }

  const body = await req.json().catch(() => ({}));
  const type = body?.type === "course" ? "course" : body?.type === "book" ? "book" : null;
  const slug = typeof body?.slug === "string" ? body.slug.trim() : "";
  if (!type || !slug) return NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400 });

  const achat = enregistrerAchat(email, type, slug);
  if (!achat) {
    return NextResponse.json({ error: "این محصول در دسترس نیست." }, { status: 404 });
  }

  return NextResponse.json({
    ok: true,
    achat: { ref: achat.ref, titre: achat.titre, montant: toman(achat.montant), date: achat.createdAt },
    message: "خرید شما با موفقیت ثبت شد.",
  });
}
