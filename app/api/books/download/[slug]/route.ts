import { NextRequest, NextResponse } from "next/server";
import fs from "node:fs";
import { verifierJeton, verifierJetonAdmin } from "@/lib/auth";
import { possede } from "@/lib/purchase";
import { lireLivre } from "@/lib/catalog";
import { cheminFichier, typeMime } from "@/lib/files";

export const dynamic = "force-dynamic";

/* GET /api/books/download/[slug] — تنها مسیر خروج فایل‌های فروشی.
   فایل هرگز در public/ نیست: فقط خریدار (یا مدیر) می‌تواند دریافت کند. */
export async function GET(req: NextRequest, ctx: { params: Promise<{ slug: string }> }) {
  const { slug } = await ctx.params;

  const livre = lireLivre(slug);
  if (!livre) return NextResponse.json({ error: "کتاب یافت نشد." }, { status: 404 });

  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  const admin = verifierJetonAdmin(req.cookies.get("adm_session")?.value);
  // Scientific Persian titles accept a public URL alias, but purchases are
  // stored under the stable internal slug used by the catalogue and account.
  const slugAchat = ["saboon-sard-sonati-fa", "grooming-mardane-fa", "retinol-fa"].includes(livre.slug)
    ? livre.slug
    : slug;
  const proprietaire = email ? await possede(email, "book", slugAchat) : false;
  if (!proprietaire && !admin) {
    return NextResponse.json({ error: "این کتاب در کتابخانه شما نیست." }, { status: 403 });
  }

  const chemin = cheminFichier(livre.slug, livre.fichier);
  if (!chemin) {
    return NextResponse.json({ error: "فایل این کتاب در حال آماده‌سازی است؛ به‌زودی در دسترس قرار می‌گیرد." }, { status: 404 });
  }

  const contenu = fs.readFileSync(chemin);
  return new NextResponse(new Uint8Array(contenu), {
    status: 200,
    headers: {
      "Content-Type": typeMime(livre.fichier || ""),
      "Content-Disposition": `attachment; filename="${encodeURIComponent(livre.fichier || "livre.pdf")}"`,
      "X-Content-Type-Options": "nosniff",
      "Cache-Control": "private, no-store",
      "Content-Length": String(contenu.length),
    },
  });
}
