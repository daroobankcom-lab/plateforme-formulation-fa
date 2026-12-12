import { NextRequest, NextResponse } from "next/server";
import { readFile } from "fs/promises";
import { existsSync } from "fs";
import path from "path";
import { appliquerLimiteGlobale } from "@/lib/http";

export const dynamic = "force-dynamic";

/* GET /api/covers/[slug] — servir l'image de couverture d'un livre
 *
 * Sécurité : le slug est validé contre une liste blanche de caractères et le
 * chemin final est vérifié comme étant DANS `content/livres/<slug>/images/couverture`.
 * Le routage de Next.js bloque déjà « .. », mais on ne dépend pas de ce seul
 * rempart (défense en profondeur).
 */
const SLUG_VALIDE = /^[a-z0-9-]{1,80}$/;

const TYPES: Record<string, string> = {
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".png": "image/png",
  ".webp": "image/webp",
};

export async function GET(
  req: NextRequest,
  { params }: { params: Promise<{ slug: string }> },
) {
  const refusGlobal = appliquerLimiteGlobale(req);
  if (refusGlobal) return refusGlobal;

  const { slug: requestedSlug } = await params;
  const slug = requestedSlug === "cold-process-and-traditional-soapmaking"
    ? "saboon-sard-sonati-fa"
    : requestedSlug === "mens-grooming-and-skincare"
      ? "grooming-mardane-fa"
      : requestedSlug;

  if (!SLUG_VALIDE.test(slug)) {
    return NextResponse.json({ error: "شناسه نامعتبر است." }, { status: 400 });
  }

  const racine = path.join(process.cwd(), "content", "livres");
  const coverDir = path.join(racine, slug, "images", "couverture");

  // Le chemin demandé doit rester sous content/livres : aucune évasion possible.
  const attendu = path.resolve(coverDir);
  const racineResolue = path.resolve(racine);
  if (attendu !== racineResolue && !attendu.startsWith(racineResolue + path.sep)) {
    return NextResponse.json({ error: "مسیر نامعتبر است." }, { status: 400 });
  }

  const possibleNames = slug === "saboon-sard-sonati-fa"
    ? ["couverture-saboon-sard-sonati-fa.jpg"]
    : [
        `couverture-${slug}.jpg`,
        `couverture-${slug}.png`,
        `couverture-${slug}.webp`,
        "couverture.jpg",
        "couverture.png",
        "couverture.webp",
      ];

  let coverPath: string | null = null;
  for (const name of possibleNames) {
    const testPath = path.join(attendu, name);
    if (existsSync(testPath)) {
      coverPath = testPath;
      break;
    }
  }

  if (!coverPath && slug !== "saboon-sard-sonati-fa" && existsSync(attendu)) {
    const { readdirSync } = await import("fs");
    const fallback = readdirSync(attendu).find((f) => /\.(jpg|jpeg|png|webp)$/i.test(f));
    if (fallback) {
      coverPath = path.join(attendu, fallback);
    }
  }

  if (!coverPath) {
    return NextResponse.json({ error: "Couverture non trouvée" }, { status: 404 });
  }

  // Ultime vérification : le fichier réellement retenu est bien dans le dossier.
  if (path.resolve(coverPath) !== attendu && !path.resolve(coverPath).startsWith(attendu + path.sep)) {
    return NextResponse.json({ error: "مسیر نامعتبر است." }, { status: 400 });
  }

  try {
    const buffer = await readFile(coverPath);
    const ext = path.extname(coverPath).toLowerCase();
    const contentType = TYPES[ext] ?? "image/jpeg";

    return new NextResponse(buffer, {
      headers: {
        "Content-Type": contentType,
        "Cache-Control": "public, max-age=86400, must-revalidate",
        "X-Content-Type-Options": "nosniff",
      },
    });
  } catch {
    return NextResponse.json({ error: "Erreur de lecture" }, { status: 500 });
  }
}
