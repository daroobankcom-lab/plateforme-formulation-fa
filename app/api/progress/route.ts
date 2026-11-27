import { NextRequest, NextResponse } from "next/server";
import { lireCoursParSlug } from "@/lib/catalog";
import { accesEspace, leconsDuCours, marquerLecon, progressionDe } from "@/lib/espace";
import { appliquerLimiteGlobale, lireCorpsJson } from "@/lib/http";

export const dynamic = "force-dynamic";

/* /api/progress — suivi des leçons faites, réservé aux inscrits du cours.
   cURL/clic du navigateur n'a jamais la main sur l'identité : email lu dans
   le cookie signé, comme partout ailleurs dans le projet.
   (Durcissement audit 2026-11 : limite de débit globale + corps JSON borné,
   comme sur toutes les autres routes de l'API.) */

type Ctx = { err?: NextResponse; slug?: string; email?: string; total?: number; admin?: boolean };

async function ctx(req: NextRequest, slug: string | null): Promise<Ctx> {
  const s = (slug || "").trim();
  const cours = s ? lireCoursParSlug(s) : null;
  if (!cours) return { err: NextResponse.json({ error: "دوره یافت نشد." }, { status: 404 }) };
  const acces = await accesEspace(s);
  if (!acces) return { err: NextResponse.json({ error: "برای این کار ابتدا وارد حساب شوید." }, { status: 401 }) };
  if (!acces.eleve) return { err: NextResponse.json({ error: "این دوره در حساب شما ثبت نشده است." }, { status: 403 }) };
  const { lecons } = leconsDuCours(cours);
  return { slug: s, email: acces.email, total: lecons.length };
}

export async function GET(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const c = await ctx(req, req.nextUrl.searchParams.get("cours"));
  if (c.err) return c.err;
  return NextResponse.json(
    { cours: c.slug, total: c.total, fait: await progressionDe(c.email!, c.slug!) },
    { headers: { "Cache-Control": "private, no-store" } },
  );
}

export async function POST(req: NextRequest) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const corps = await lireCorpsJson(req);
  if (!corps.ok) return corps.reponse;
  const body = (corps.valeur ?? {}) as { cours?: string; lecon?: number; fait?: boolean };
  const id = Number(body?.lecon);
  const c = await ctx(req, body?.cours ?? null);
  if (c.err) return c.err;
  if (!Number.isInteger(id) || id < 1 || id > (c.total ?? 0)) {
    return NextResponse.json({ error: "شمارهٔ درس نامعتبر است." }, { status: 400 });
  }
  const fait = await marquerLecon(c.email!, c.slug!, id, body?.fait !== false);
  return NextResponse.json({ ok: true, fait, total: c.total });
}
