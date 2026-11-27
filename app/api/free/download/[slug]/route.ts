import { NextRequest, NextResponse } from "next/server";
import fs from "node:fs";
import { verifierJetonTelechargement, NOM_COOKIE_TELECHARGEMENT } from "@/lib/otp";
import { trouverRessource, cheminFichierGratuit, enregistrerDemande } from "@/lib/ressources-gratuites";
import { typeMime } from "@/lib/files";
import { tentative } from "@/lib/rate-limit";
import { appliquerLimiteGlobale } from "@/lib/http";

export const dynamic = "force-dynamic";

/* GET /api/free/download/[slug] — دانلود منبع رایگان.
   تنها مسیر خروجی فایل‌های content/gratuit/ : هرگز در public/ نیستند و
   دانلود فقط با کوکی کوتاه‌مدتِ otp_dl ممکن است که در /api/otp/verify
   (پس از تأیید کد پیامکی but="download") صادر می‌شود.
   هر دانلود موفق ثبت می‌شود (شماره + منبع + تاریخ) تا در پنل مدیریت
   بخش «شماره‌های موبایل» قابل پیگیری باشد. */
export async function GET(req: NextRequest, ctx: { params: Promise<{ slug: string }> }) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const { slug } = await ctx.params;

  const telephone = verifierJetonTelechargement(req.cookies.get(NOM_COOKIE_TELECHARGEMENT)?.value);
  if (!telephone) {
    return NextResponse.json(
      { error: "برای دانلود، ابتدا شمارهٔ موبایل خود را با کد پیامکی تأیید کنید." },
      { status: 403 },
    );
  }

  // سقف دانلود برای هر شمارهٔ تأییدشده — ضد دانلود خودکار انبوه.
  const limite = tentative("free-download", "tel:" + telephone);
  if (!limite.ok) {
    return NextResponse.json(
      { error: "درخواست‌های دانلود زیادی انجام شده است؛ کمی بعد دوباره تلاش کنید." },
      { status: 429, headers: { "Retry-After": String(Math.max(1, limite.reessayerDans)) } },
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

  // ثبت درخواست (پس از همهٔ بررسی‌ها — فقط دانلودهای واقعاً ممکن).
  // ثبت در PostgreSQL — و هرگز نباید دانلودِ موفق را بشکند (خطا فقط لاگ).
  try {
    await enregistrerDemande(telephone, ressource.slug, ressource.titre);
  } catch (e) {
    console.error(
      "[api/free/download] ثبت درخواست دانلود ناموفق (دانلود ادامه یافت) :",
      e instanceof Error ? e.message : e,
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
