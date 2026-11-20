import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { lireOrder } from "@/lib/orders";
import { lireCoursParSlug, lireLivre, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
import { enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

type Props = { params: Promise<{ ref: string }> };

/* GET /api/orders/[ref] — lire une commande */
export async function GET(req: NextRequest, { params }: Props) {
  const { ref } = await params;
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) {
    return NextResponse.json({ error: "غیرمجاز" }, { status: 401 });
  }

  const order = await lireOrder(ref);
  if (!order || order.email !== email.trim().toLowerCase()) {
    return NextResponse.json({ error: "سفارش یافت نشد." }, { status: 404 });
  }

  const commandeAvecSlugsPublics = {
    ...order,
    lines: order.lines.map((line) => {
      const cours = line.type === "course" ? lireCoursParSlug(line.slug) : null;
      const livre = line.type === "book" ? lireLivre(line.slug) : null;
      return {
        ...line,
        urlSlug: cours ? urlSlugCours(cours) : livre ? urlSlugLivre(livre) : line.slug,
      };
    }),
  };

  return NextResponse.json(commandeAvecSlugsPublics, { headers: enTetesPrives() });
}
