import { NextRequest, NextResponse } from "next/server";
import fs from "node:fs";
import path from "node:path";
import { appliquerLimiteGlobale } from "@/lib/http";
import { lireLivre } from "@/lib/catalog";

export const dynamic = "force-dynamic";

/* GET /api/books/samples/[slug]/[fichier] — صفحات نمونهٔ واترمارک‌شدهٔ یک عنوان.
 *
 * چرا این مسیر: PDF کامل هرگز عمومی نیست (/api/books/download پشت مالکیت است)،
 * اما پیش‌نمایش صفحات باید در صفحهٔ عمومی کتاب دیده شود. این مسیر فقط همان
 * تصاویر واترمارک‌شدهٔ همین عنوان را سرو می‌کند — نه فایل اصلی و نه هر مسیر
 * دیگری داخل پوشهٔ عنوان.
 *
 * قواعد:
 *   ۱) slug فقط حروف کوچک، عدد و خط‌تیره؛ نام فایل فقط page-NN.jpg.
 *   ۲) مسیر نهایی باید دقیقاً داخل content/livres/<slug>/images/pages باشد.
 *   ۳) فقط عناوین منتشرشده پیش‌نمایش دارند.
 */
const SLUG_VALIDE = /^[a-z0-9-]{1,80}$/;
const FICHIER_VALIDE = /^page-\d{2}\.jpg$/;

export async function GET(
  req: NextRequest,
  ctx: { params: Promise<{ slug: string; fichier: string }> },
) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const { slug, fichier } = await ctx.params;
  if (!SLUG_VALIDE.test(slug) || !FICHIER_VALIDE.test(fichier)) {
    return NextResponse.json({ error: "درخواست نامعتبر است." }, { status: 400 });
  }

  const livre = lireLivre(slug);
  if (!livre || !livre.publie) {
    return NextResponse.json({ error: "این عنوان یافت نشد." }, { status: 404 });
  }

  const racine = path.resolve(process.cwd(), "content", "livres");
  const cible = path.resolve(racine, slug, "images", "pages", fichier);
  if (
    !cible.startsWith(racine + path.sep) ||
    !fs.existsSync(cible) ||
    !fs.statSync(cible).isFile()
  ) {
    return NextResponse.json({ error: "صفحهٔ نمونه یافت نشد." }, { status: 404 });
  }

  const contenu = fs.readFileSync(cible);
  return new NextResponse(new Uint8Array(contenu), {
    status: 200,
    headers: {
      "Content-Type": "image/jpeg",
      "Cache-Control": "public, max-age=86400",
      "X-Content-Type-Options": "nosniff",
      "Content-Length": String(contenu.length),
    },
  });
}
