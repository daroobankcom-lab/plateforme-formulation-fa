import { NextRequest, NextResponse } from "next/server";
import { verifierJeton } from "@/lib/auth";
import { sansSecret, trouverCompte } from "@/lib/users";
import { achatsDe } from "@/lib/purchase";
import { lireCoursParSlug, lireLivre, urlSlugCours, urlSlugLivre } from "@/lib/catalog";
import { toman, dateFa } from "@/lib/store";
import { enTetesPrives } from "@/lib/http";

export const dynamic = "force-dynamic";

/* GET /api/account — حساب کاربری + کتابخانه + دوره‌ها، در یک پاسخ */
export async function GET(req: NextRequest) {
  const email = verifierJeton(req.cookies.get("auth_token")?.value);
  if (!email) return NextResponse.json({ error: "وارد نشده‌اید." }, { status: 401 });

  const compte = trouverCompte(email);
  if (!compte) return NextResponse.json({ error: "وارد نشده‌اید." }, { status: 401 });

  const achats = achatsDe(email);
  const books = [];
  const courses = [];
  for (const a of achats) {
    if (a.type === "book") {
      const livre = lireLivre(a.slug);
      if (!livre) continue;
      books.push({
        ref: a.ref,
        date: dateFa(a.createdAt),
        titre: livre.titre,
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

  return NextResponse.json({ user: sansSecret(compte), books, courses }, { headers: enTetesPrives() });
}
