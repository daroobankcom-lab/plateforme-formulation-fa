"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { cookies } from "next/headers";
import {
  creerJetonAdmin,
  identifiantsAdminValides,
  verifierJetonAdmin,
  NOM_COOKIE_ADMIN,
  DUREE_COOKIE_ADMIN,
} from "@/lib/auth";
import { ecrireJson, lireJson, slugifier } from "@/lib/store";
import { lireLivre, lireLivres, slugLibreLivre, type Livre } from "@/lib/catalog";
import { enregistrerFichier } from "@/lib/files";

/* اکشن‌های پنل مدیریت — هر تغییری ابتدا نشست مدیر را بررسی می‌کند. */

async function exigerAdmin(): Promise<string> {
  const jar = await cookies();
  const u = verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  if (!u) redirect("/admin/login");
  return u;
}

function texte(fd: FormData, cle: string): string {
  const v = fd.get(cle);
  return typeof v === "string" ? v.trim() : "";
}

function nombre(fd: FormData, cle: string, defaut: number): number {
  const n = Number(texte(fd, cle));
  return Number.isFinite(n) && n >= 0 ? n : defaut;
}

function retourner(chemin: string, etat: "ok" | "ko", message: string): never {
  redirect(chemin + "?etat=" + etat + "&message=" + encodeURIComponent(message));
}

/* --------------------------------- نشست --------------------------------- */

export async function connexionAdmin(fd: FormData): Promise<void> {
  const utilisateur = texte(fd, "utilisateur");
  const motDePasse = texte(fd, "motDePasse");
  if (!identifiantsAdminValides(utilisateur, motDePasse)) {
    retourner("/admin/login", "ko", "نام کاربری یا رمز عبور نادرست است.");
  }
  const jar = await cookies();
  jar.set(NOM_COOKIE_ADMIN, creerJetonAdmin(utilisateur), {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: DUREE_COOKIE_ADMIN,
  });
  redirect("/admin");
}

export async function deconnexionAdmin(): Promise<void> {
  const jar = await cookies();
  jar.delete(NOM_COOKIE_ADMIN);
  redirect("/admin/login");
}

/* --------------------------------- کتاب‌ها --------------------------------- */

export async function enregistrerLivreAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();

  const slugInitial = texte(fd, "slug");
  const titre = texte(fd, "titre");
  if (titre.length < 3) retourner("/admin/books", "ko", "عنوان کتاب باید حداقل ۳ کاراکتر باشد.");

  const existant = slugInitial ? lireLivre(slugInitial) : null;
  const slug = existant ? existant.slug : slugLibreLivre(titre);

  const livre: Livre = {
    slug,
    titre,
    sousTitre: texte(fd, "sousTitre"),
    auteur: texte(fd, "auteur") || "گروه آموزشی کاسمتیک‌پرو",
    resume: texte(fd, "resume"),
    description: texte(fd, "description"),
    sommaire: texte(fd, "sommaire")
      .split("\n")
      .map((l) => l.replace(/^[-•]\s*/, "").trim())
      .filter((l) => l.length > 0),
    prix: nombre(fd, "prix", 0),
    pages: nombre(fd, "pages", 0),
    format: texte(fd, "format") || "PDF",
    couleur: texte(fd, "couleur") || "laiton",
    fichier: existant ? existant.fichier : null,
    couverture: texte(fd, "couverture") || null,
    publie: texte(fd, "publie") === "on",
    maj: new Date().toISOString(),
  };

  // فایل فروشی: در content/books ذخیره می‌شود — هرگز در public/
  const fichier = fd.get("fichier");
  if (fichier instanceof File && fichier.size > 0) {
    if (fichier.size > 60 * 1024 * 1024) retourner("/admin/books", "ko", "حجم فایل بیش از ۶۰ مگابایت است.");
    if (!/\.(pdf|epub|zip)$/i.test(fichier.name)) retourner("/admin/books", "ko", "فرمت فایل باید PDF یا ePub یا zip باشد.");
    const tampon = Buffer.from(await fichier.arrayBuffer());
    livre.fichier = enregistrerFichier(slug, fichier.name, tampon);
  }

  const tous = lireLivres();
  const i = tous.findIndex((l) => l.slug === slug);
  if (i >= 0) tous[i] = livre;
  else tous.push(livre);
  ecrireJson("books.json", tous);

  revalidatePath("/admin/books");
  revalidatePath("/books");
  retourner("/admin/books", "ok", existant ? "کتاب به‌روزرسانی شد." : "کتاب ایجاد شد.");
}

export async function basculerPublicationLivre(fd: FormData): Promise<void> {
  await exigerAdmin();
  const slug = texte(fd, "slug");
  const livre = lireLivre(slug);
  if (!livre) retourner("/admin/books", "ko", "کتاب یافت نشد.");

  const tous = lireLivres().map((l) => (l.slug === slug ? { ...l, publie: !l.publie, maj: new Date().toISOString() } : l));
  ecrireJson("books.json", tous);
  revalidatePath("/admin/books");
  revalidatePath("/books");
  retourner("/admin/books", "ok", livre.publie ? "کتاب از فروش برداشته شد." : "کتاب منتشر شد.");
}

export async function supprimerLivreAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const slug = texte(fd, "slug");
  if (!lireLivre(slug)) retourner("/admin/books", "ko", "کتاب یافت نشد.");
  ecrireJson("books.json", lireLivres().filter((l) => l.slug !== slug));
  revalidatePath("/admin/books");
  revalidatePath("/books");
  retourner("/admin/books", "ok", "کتاب از کاتالوگ حذف شد (سوابق خرید حفظ می‌شوند).");
}

/* --------------------------------- پیام‌ها --------------------------------- */

export async function marquerMessageLu(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  const liste = lireJson<{ id: string; lu: boolean }[]>("messages.json", []);
  ecrireJson(
    "messages.json",
    liste.map((m) => (m.id === id ? { ...m, lu: true } : m))
  );
  revalidatePath("/admin/orders");
  retourner("/admin/orders", "ok", "پیام خوانده‌شده علامت خورد.");
}
