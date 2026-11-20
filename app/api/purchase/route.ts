import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { enregistrerAchat } from "@/lib/purchase";
import { toman } from "@/lib/store";
import { appliquerLimiteGlobale, lireCorpsJson, enTetesPrives } from "@/lib/http";
import { ipClient, tentative, reinitialiser } from "@/lib/rate-limit";

export const dynamic = "force-dynamic";

/* POST /api/purchase — ثبت خرید (کتاب یا دوره) برای کاربر واردشده.
   حالت نمایشی: تأیید فوری بدون پرداخت واقعی. قیمت فقط سمت سرور خوانده می‌شود. */
export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json(
      { error: "برای خرید ابتدا وارد شوید." },
      { status: 401, headers: enTetesPrives() },
    );
  }

  const cle = `${ipClient(req.headers)}|${email}`;
  const limite = tentative("purchase", cle);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "تلاش‌های زیادی انجام شد. کمی بعد دوباره امتحان کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const type = body?.type === "course" ? "course" : body?.type === "book" ? "book" : null;
  const slug = typeof body?.slug === "string" ? body.slug.trim() : "";
  if (!type || !slug) {
    return NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }

  const achat = await enregistrerAchat(email, type, slug);
  if (!achat) {
    return NextResponse.json(
      { error: "این محصول در دسترس نیست." },
      { status: 404, headers: enTetesPrives() },
    );
  }

  reinitialiser("purchase", cle);

  return NextResponse.json(
    {
      ok: true,
      achat: { ref: achat.ref, titre: achat.titre, montant: toman(achat.montant), date: achat.createdAt },
      message: "خرید شما با موفقیت ثبت شد.",
    },
    { headers: enTetesPrives() },
  );
}
