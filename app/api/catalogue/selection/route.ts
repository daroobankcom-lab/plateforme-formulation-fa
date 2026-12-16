import { NextRequest, NextResponse } from "next/server";
import { lireCours, lireLivresPublies, titreAffichage } from "@/lib/catalog";
import { FORMATIONS_EN_LIGNE } from "@/lib/formations-en-ligne";
import { ATELIERS } from "@/lib/ateliers";
import { appliquerLimiteGlobale, enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

/* GET /api/catalogue/selection — گزیده‌ای برای «محصول دیگری در نظر دارید؟»
 * داخل صفحهٔ سبد خرید (خواست مدیر ۲۰۲۶-۱۲).
 *
 * چهار خانواده، هر بار با نمونهٔ تصادفی (چرخشی) :
 *   • دوره‌های ویدیویی (۳۱)  — قابل افزودن به سبد ;
 *   • دوره‌های آنلاین (۲۰)   — قابل افزودن به سبد ;
 *   • کارگاه‌های حضوری (۱۴)  — بدون قیمت/خرید آنلاین؛ فقط لینک صفحهٔ کارگاه‌ها ;
 *   • کتاب‌ها (۵۵)           — قابل افزودن به سبد.
 *
 * عمومی (دادهٔ همان کاتالوگ عمومی سایت — هیچ دادهٔ خصوصی)؛ افزودنِ نهایی
 * سمت سرور با POST /api/cart اعتبارسنجی می‌شود (قیمت از کاتالوگ، نه کلاینت).
 */

type ItemSelection = {
  type: "course" | "formation" | "book" | "atelier";
  slug: string;
  titre: string;
  sousTitre: string;
  prix: number;
};

function melanger<T>(t: T[]): T[] {
  const c = [...t];
  for (let i = c.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [c[i], c[j]] = [c[j], c[i]];
  }
  return c;
}

export async function GET(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const cours: ItemSelection[] = melanger(lireCours())
    .slice(0, 6)
    .map((c) => ({ type: "course", slug: c.slug, titre: c.titre, sousTitre: c.sousTitre, prix: c.prix }));

  const formations: ItemSelection[] = melanger(FORMATIONS_EN_LIGNE)
    .slice(0, 5)
    .map((f) => ({ type: "formation", slug: f.slug, titre: f.titre, sousTitre: f.famille, prix: f.prix }));

  const ateliers: ItemSelection[] = melanger(ATELIERS)
    .slice(0, 4)
    .map((a) => ({ type: "atelier", slug: "", titre: a.titre, sousTitre: "برگزاری حضوری — نوبت‌دهی از صفحهٔ کارگاه‌ها", prix: 0 }));

  const livres: ItemSelection[] = melanger(lireLivresPublies())
    .slice(0, 6)
    .map((l) => ({ type: "book", slug: l.slug, titre: titreAffichage(l), sousTitre: l.sousTitre, prix: l.prix ?? 0 }));

  return NextResponse.json(
    { cours, formations, ateliers, livres },
    { headers: { "Cache-Control": "no-store", ...enTetesPrives() } },
  );
}
