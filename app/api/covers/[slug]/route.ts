import { NextRequest, NextResponse } from "next/server";
import { readFile } from "fs/promises";
import { existsSync } from "fs";
import path from "path";

export const dynamic = "force-dynamic";

/* GET /api/covers/[slug] — servir l'image de couverture d'un livre */
export async function GET(
  req: NextRequest,
  { params }: { params: Promise<{ slug: string }> },
) {
  const { slug } = await params;

  // Chercher l'image de couverture
  const coverDir = path.join(process.cwd(), "content", "livres", slug, "images", "couverture");
  
  // Essayer différents noms de fichiers
  const possibleNames = [
    `couverture-${slug}.jpg`,
    `couverture-${slug}.png`,
    "couverture.jpg",
    "couverture.png",
  ];

  let coverPath: string | null = null;
  for (const name of possibleNames) {
    const testPath = path.join(coverDir, name);
    if (existsSync(testPath)) {
      coverPath = testPath;
      break;
    }
  }

  if (!coverPath && existsSync(coverDir)) {
    const { readdirSync } = await import("fs");
    const fallback = readdirSync(coverDir).find((f) => /\.(jpg|jpeg|png|webp)$/i.test(f));
    if (fallback) {
      coverPath = path.join(coverDir, fallback);
    }
  }

  if (!coverPath) {
    return NextResponse.json({ error: "Couverture non trouvée" }, { status: 404 });
  }

  try {
    const buffer = await readFile(coverPath);
    const ext = path.extname(coverPath).toLowerCase();
    const contentType = ext === ".png" ? "image/png" : "image/jpeg";

    return new NextResponse(buffer, {
      headers: {
        "Content-Type": contentType,
        "Cache-Control": "public, max-age=31536000, immutable",
      },
    });
  } catch (error) {
    return NextResponse.json({ error: "Erreur de lecture" }, { status: 500 });
  }
}
