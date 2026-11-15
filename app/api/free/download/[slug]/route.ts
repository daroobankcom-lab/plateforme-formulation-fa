import { NextRequest, NextResponse } from "next/server";
import fs from "node:fs";
import { verifierJetonTelechargement, NOM_COOKIE_TELECHARGEMENT } from "@/lib/otp";
import { trouverRessource, cheminFichierGratuit } from "@/lib/ressources-gratuites";
import { typeMime } from "@/lib/files";

export const dynamic = "force-dynamic";

/* GET /api/free/download/[slug] — دانلود منبع رایگان.
   تنها مسیر خروجی فایل‌های content/gratuit/ : هرگز در public/ نیستند و
   دانلود فقط با کوکی کوتاه‌مدتِ otp_dl ممکن است که در /api/otp/verify
   (پس از تأیید کد پیامکی but="download") صادر می‌شود. */
export async function GET(req: NextRequest, ctx: { params: Promise<{ slug: string }> }) {
  const { slug } = await ctx.params;

  const telephone = verifierJetonTelechargement(req.cookies.get(NOM_COOKIE_TELECHARGEMENT)?.value);
  if (!telephone) {
    return NextResponse.json(
      { error: "برای دانلود، ابتدا شمارهٔ موبایل خود را با کد پیامکی تأیید کنید." },
      { status: 403 },
    );
  }

  const ressource = trouverRessource(slug);
  if (!ressource || !ressource.publie) {
    return NextResponse.json({ error: "این منبع یافت نشد." }, { status: 404 });
  }

  const chemin = cheminFichierGratuit(ressource.fichier);
  if (!chemin || !fs.existsSync(chemin)) {
    return NextResponse.json(
      { error: "فایل این منبع در حال آماده‌سازی است؛ به‌زودی در دسترس قرار می‌گیرد." },
      { status: 404 },
    );
  }

  const contenu = fs.readFileSync(chemin);
  return new NextResponse(new Uint8Array(contenu), {
    status: 200,
    headers: {
      "Content-Type": typeMime(ressource.fichier),
      "Content-Disposition": `attachment; filename="${encodeURIComponent(ressource.fichier)}"`,
      "X-Content-Type-Options": "nosniff",
      "Cache-Control": "private, no-store",
      "Content-Length": String(contenu.length),
    },
  });
}
