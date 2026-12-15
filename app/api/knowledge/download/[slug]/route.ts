import { NextRequest, NextResponse } from "next/server";
import fs from "node:fs";
import { verifierJetonTelechargement, NOM_COOKIE_TELECHARGEMENT } from "@/lib/otp";
import { tentative } from "@/lib/rate-limit";
import { enTetesPrives } from "@/lib/http";
import { enregistrerTelechargementKgb, trouverIngredient, lireFormulations } from "@/lib/encyclopedie";
import { cheminPdfEncyclopedie } from "@/lib/files";

export const dynamic = "force-dynamic";

/* GET /api/knowledge/download/[slug] — دانلود PDF صفحهٔ دانشنامهٔ تخصصی.
 *
 * قالب slug : «formulation:<slug>» یا «ingredient:<slug>».
 *
 * قواعد (ایمن با خطای ۴۰۳ خلاصه می‌شود — مسیر خروجی فایل هرگز عمومی نیست):
 *   ۱) کوکی کوتاه‌مدت otp_dl الزامی است — همان دروازهٔ OTP عمومی سایت
 *      (/api/otp/send + /api/otp/verify با but="download")؛ دروازهٔ جدیدی ساخته نمی‌شود.
 *   ۲) محدودیت دانلود برای هر شمارهٔ تأییدشده (ضد دانلود خودکار انبوه).
 *   ۳) فایل‌های PDF از content/encyclopedie/<type>/<slug>.pdf سرو می‌شوند —
 *      هرگز در public/ قرار نمی‌گیرند (تولید: scripts/generer-pdf-encyclopedie.mjs).
 *   ۴) هر دانلود موفق در kgb_telechargements ثبت می‌شود (آمار دانشنامه)؛
 *      خطای ثبت هرگز دانلود را نمی‌شکند.
 */
export async function GET(req: NextRequest, ctx: { params: Promise<{ slug: string }> }) {
  const { slug: brut } = await ctx.params;

  const telephone = verifierJetonTelechargement(req.cookies.get(NOM_COOKIE_TELECHARGEMENT)?.value);
  if (!telephone) {
    return NextResponse.json(
      { error: "برای دانلود، ابتدا شمارهٔ موبایل خود را با کد پیامکی تأیید کنید." },
      { status: 403, headers: enTetesPrives() },
    );
  }

  const limite = tentative("kgb-download", "tel:" + telephone);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "درخواست‌های دانلود زیادی انجام شده است؛ کمی بعد دوباره تلاش کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)), ...enTetesPrives() } },
    );
  }

  // قالب «<type>:<slug>» — نوع و موجودیت اعتبارسنجی می‌شوند.
  const sep = brut.indexOf(":");
  if (sep < 1) {
    return NextResponse.json({ error: "نشانی فایل نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }
  const type = brut.slice(0, sep);
  const slug = brut.slice(sep + 1);

  if (type !== "formulation" && type !== "ingredient") {
    return NextResponse.json({ error: "نوع فایل نامعتبر است." }, { status: 400, headers: enTetesPrives() });
  }

  const entite = type === "formulation" ? trouverFormulationParSlug(slug) : trouverIngredient(slug);
  if (!entite || !entite.publie) {
    return NextResponse.json({ error: "این صفحه در دانشنامه یافت نشد." }, { status: 404, headers: enTetesPrives() });
  }

  // مسیر فقط از طریق رزولوکنندهٔ اعتبارسنجی‌شده ساخته می‌شود — هرگز از
  // رشتهٔ خام URL. نوع و اسلاگ در همین لایه سفت‌وسخت بررسی می‌شوند.
  const chemin = cheminPdfEncyclopedie(type, slug);
  if (!chemin || !fs.existsSync(chemin)) {
    return NextResponse.json(
      { error: "نسخهٔ PDF این صفحه در حال آماده‌سازی است؛ به‌زودی در دسترس قرار می‌گیرد." },
      { status: 503, headers: enTetesPrives() },
    );
  }

  // آمار دانلود — بهترین تلاش؛ شکست آن هرگز دانلود کاربر را متوقف نمی‌کند.
  try {
    await enregistrerTelechargementKgb(type, slug, telephone);
  } catch (e) {
    console.error(
      "[api/knowledge/download] ثبت آمار ناموفق (دانلود ادامه یافت) :",
      e instanceof Error ? e.message : e,
    );
  }

  const contenu = fs.readFileSync(chemin);
  return new NextResponse(new Uint8Array(contenu), {
    status: 200,
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": `attachment; filename="${encodeURIComponent(slug)}.pdf"`,
      "X-Content-Type-Options": "nosniff",
      "Cache-Control": "private, no-store",
      "Content-Length": String(contenu.length),
    },
  });
}

/* فرمولاسیون مستقل از دسته (slug جهانی است) — از پایگاه JSON. */
function trouverFormulationParSlug(slug: string): { slug: string; publie: boolean } | null {
  return lireFormulations().find((f) => f.slug === slug) ?? null;
}
