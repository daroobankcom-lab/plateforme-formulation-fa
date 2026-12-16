import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { sansSecret, trouverCompte, miseAJourProfilCompte, validerCodeMelli } from "@/lib/users";
import { achatsDe } from "@/lib/purchase";
import { lireCoursParSlug, lireLivre, titreAffichage, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
import { toman, dateFa } from "@/lib/store";
import { trouverFormation } from "@/lib/formations-en-ligne";
import { enTetesPrives, lireCorpsJson, appliquerLimiteGlobale } from "@/lib/http";

export const dynamic = "force-dynamic";

/* POST /api/account — تکمیل پروفایل : ثبت/به‌روزرسانی «نام و نام خانوادگی».
   نام روی گواهینامهٔ دوره‌ها درج می‌شود؛ ثبت‌نامِ یک‌مرحله‌ای نام نمی‌پرسد،
   این مسیر جای تکمیل آن است. هویت فقط از کوکی امضاشده خوانده می‌شود. */
export async function POST(req: NextRequest) {
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) return NextResponse.json({ error: "وارد نشده‌اید." }, { status: 401, headers: enTetesPrives() });

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as Record<string, unknown>;

  const nom = typeof body.name === "string" ? body.name.trim().slice(0, 120) : "";
  if (nom.length < 3 || nom.length > 120) {
    return NextResponse.json(
      { error: "نام و نام خانوادگی باید بین ۳ تا ۱۲۰ نویسه باشد." },
      { status: 400, headers: enTetesPrives() },
    );
  }

  // کد ملی — اختیاری برای سازگاری با فرم‌های قدیمی؛ اگر فرستاده شود باید
  // معتبر باشد (۱۰ رقم + رقم کنترل؛ ارقام فارسی/عربی نرمال می‌شوند).
  let melli: string | undefined;
  if (body.codeMelli !== undefined) {
    const brut = typeof body.codeMelli === "string" ? body.codeMelli : "";
    if (brut.trim() === "") {
      return NextResponse.json(
        { error: "کد ملی را وارد کنید (۱۰ رقم)." },
        { status: 400, headers: enTetesPrives() },
      );
    }
    const valide = validerCodeMelli(brut);
    if (!valide) {
      return NextResponse.json(
        { error: "کد ملی معتبر نیست — ۱۰ رقم با رقم کنترل درست وارد کنید." },
        { status: 400, headers: enTetesPrives() },
      );
    }
    melli = valide;
  }

  try {
    const compte = await miseAJourProfilCompte(email, nom, melli);
    if (!compte) {
      return NextResponse.json({ error: "حساب یافت نشد." }, { status: 404, headers: enTetesPrives() });
    }
    return NextResponse.json({ ok: true, user: sansSecret(compte) }, { headers: enTetesPrives() });
  } catch (e) {
    console.error("[api/account] خطا در تکمیل پروفایل :", e instanceof Error ? e.message : e);
    return NextResponse.json(
      { error: "ذخیرهٔ نام ممکن نشد؛ دوباره تلاش کنید." },
      { status: 500, headers: enTetesPrives() },
    );
  }
}

/* GET /api/account — حساب کاربری + کتابخانه + دوره‌ها، در یک پاسخ */
export async function GET(req: NextRequest) {
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) return NextResponse.json({ error: "وارد نشده‌اید." }, { status: 401 });

  const compte = await trouverCompte(email);
  if (!compte) return NextResponse.json({ error: "وارد نشده‌اید." }, { status: 401 });

  const achats = await achatsDe(email);
  const books = [];
  const courses = [];
  const formations = [];
  for (const a of achats) {
    if (a.type === "book") {
      const livre = lireLivre(a.slug);
      if (!livre) continue;
      books.push({
        ref: a.ref,
        date: dateFa(a.createdAt),
        titre: titreAffichage(livre),
        sousTitre: livre.sousTitre,
        auteur: livre.auteur,
        slug: livre.slug,
        urlSlug: urlSlugLivre(livre),
        pages: livre.pages,
        format: livre.format,
        couleur: livre.couleur,
        couverture: livre.couverture,
        telechargeable: Boolean(livre.fichier),
      });
    } else if (a.type === "formation") {
      const formation = trouverFormation(a.slug);
      if (!formation) continue;
      formations.push({
        ref: a.ref,
        date: dateFa(a.createdAt),
        titre: formation.titre,
        sousTitre: formation.sousTitre,
        slug: formation.slug,
        niveau: formation.niveau,
        seances: formation.seances,
        dureeHeures: formation.dureeHeures,
        montant: toman(a.montant),
      });
    } else {
      const cours = lireCoursParSlug(a.slug);
      if (!cours) continue;
      courses.push({
        ref: a.ref,
        date: dateFa(a.createdAt),
        titre: cours.titre,
        sousTitre: cours.sousTitre,
        slug: cours.slug,
        urlSlug: urlSlugCours(cours),
        niveau: cours.niveau,
        seances: cours.seances,
        dureeHeures: cours.dureeHeures,
        couleur: cours.couleur,
        montant: toman(a.montant),
      });
    }
  }

  return NextResponse.json({ user: sansSecret(compte), books, courses, formations }, { headers: enTetesPrives() });
}
