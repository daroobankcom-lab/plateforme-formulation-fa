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
import { lireArticle, lireLivre, lireLivres, lireTousArticles, slugLibreLivre, type Article, type BlocArticle, type Livre } from "@/lib/catalog";
import { enregistrerFichier } from "@/lib/files";
import { empreinteArticle, genererVariante, lireVariantes, modifierVariante, plateforme, publierVariante } from "@/lib/distribution";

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

/* ----------------------- مقالات و توزیع چندکاناله ----------------------- */

function blocsDepuisTexte(contenu: string): BlocArticle[] {
  return contenu.split(/\n{2,}/).map((morceau) => morceau.trim()).filter(Boolean).map((morceau) => {
    const imgMatch = morceau.match(/^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)$/);
    if (imgMatch) {
      return { t: "img" as const, alt: imgMatch[1].trim(), src: imgMatch[2].trim(), ...(imgMatch[3] ? { legende: imgMatch[3].trim() } : {}) };
    }
    if (morceau.startsWith("## ")) return { t: "h2" as const, c: morceau.slice(3).trim() };
    if (morceau.startsWith("### ")) return { t: "h3" as const, c: morceau.slice(4).trim() };
    if (morceau.startsWith("> ")) return { t: "quote" as const, c: morceau.slice(2).trim() };
    const lignes = morceau.split("\n").map((l) => l.trim());
    if (lignes.every((l) => /^[-•] /.test(l))) return { t: "ul" as const, items: lignes.map((l) => l.replace(/^[-•] /, "")) };
    return { t: "p" as const, c: morceau };
  });
}

export async function enregistrerArticleAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const slugInitial = texte(fd, "slug");
  const titre = texte(fd, "titre");
  const contenu = texte(fd, "contenu");
  if (titre.length < 5 || contenu.length < 80) retourner("/admin/distribution", "ko", "عنوان یا متن مقاله خیلی کوتاه است.");
  const existant = slugInitial ? lireArticle(slugInitial, true) : null;
  const tous = lireTousArticles();
  let slug = existant?.slug || slugifier(texte(fd, "slugSouhaite"));
  if (!slug) slug = "article-" + Date.now().toString(36);
  if (!existant && tous.some((a) => a.slug === slug)) slug += "-" + Date.now().toString(36);
  const article: Article = {
    slug, titre,
    categorie: texte(fd, "categorie") || "آموزش",
    date: texte(fd, "date") || new Date().toISOString().slice(0, 10),
    auteur: texte(fd, "auteur") || "گروه آموزشی کاسمتیک‌پرو",
    extrait: texte(fd, "extrait"), image: null,
    blocs: blocsDepuisTexte(contenu), publie: texte(fd, "publie") === "on",
  };
  const index = tous.findIndex((a) => a.slug === slug);
  if (index >= 0) tous[index] = article; else tous.unshift(article);
  ecrireJson("articles.json", tous);
  revalidatePath("/blog");
  revalidatePath("/blog/" + slug);
  revalidatePath("/admin/distribution");
  retourner("/admin/distribution", "ok", article.publie ? "مقاله منتشر شد و برای توزیع آماده است." : "پیش‌نویس مقاله ذخیره شد.");
}

export async function genererDistributionAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const slug = texte(fd, "articleSlug");
  const article = lireArticle(slug, true);
  const cible = texte(fd, "plateforme");
  if (!article || !article.publie) retourner("/admin/distribution", "ko", "ابتدا مقاله اصلی را منتشر کنید.");
  try {
    await genererVariante(article, cible);
  } catch (e) {
    retourner("/admin/distribution", "ko", e instanceof Error ? e.message : "تولید محتوا ناموفق بود.");
  }
  revalidatePath("/admin/distribution");
  retourner("/admin/distribution", "ok", "پیش‌نویس فارسی با OmniRoute ساخته شد؛ لطفاً آن را بازبینی کنید.");
}

export async function enregistrerVarianteAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  const titre = texte(fd, "titre");
  const corps = texte(fd, "corps");
  if (!titre || !corps) retourner("/admin/distribution", "ko", "عنوان و متن الزامی هستند.");
  modifierVariante(id, { titre, corps, etat: "brouillon", erreur: undefined });
  revalidatePath("/admin/distribution");
  retourner("/admin/distribution", "ok", "تغییرات ذخیره شد؛ برای انتشار دوباره تأیید کنید.");
}

export async function approuverVarianteAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  const v = lireVariantes().find((x) => x.id === id);
  const article = v ? lireArticle(v.articleSlug, true) : null;
  if (!v || !article || empreinteArticle(article) !== v.revision) {
    retourner("/admin/distribution", "ko", "مقاله اصلی تغییر کرده است؛ نسخه تازه‌ای تولید کنید.");
  }
  modifierVariante(id, { etat: "approuve", approuveLe: new Date().toISOString(), erreur: undefined });
  revalidatePath("/admin/distribution");
  retourner("/admin/distribution", "ok", "محتوا تأیید شد و آماده انتشار است.");
}

export async function publierVarianteAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  const v = lireVariantes().find((x) => x.id === id);
  if (!v) retourner("/admin/distribution", "ko", "پیش‌نویس یافت نشد.");
  const article = lireArticle(v.articleSlug, true);
  if (!article || empreinteArticle(article) !== v.revision) {
    retourner("/admin/distribution", "ko", "مقاله اصلی پس از تولید این نسخه تغییر کرده است؛ نسخه تازه‌ای تولید کنید.");
  }
  try {
    const recu = await publierVariante(v);
    modifierVariante(id, { etat: "publie", publieLe: new Date().toISOString(), externalId: recu.id, externalUrl: recu.url, erreur: undefined });
  } catch (e) {
    const message = e instanceof Error ? e.message : "انتشار ناموفق بود.";
    modifierVariante(id, { etat: "echec", erreur: message });
    retourner("/admin/distribution", "ko", message);
  }
  revalidatePath("/admin/distribution");
  retourner("/admin/distribution", "ok", "انتشار از طریق API رسمی انجام شد.");
}

export async function enregistrerPublicationManuelleAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  const v = lireVariantes().find((x) => x.id === id);
  if (!v) retourner("/admin/distribution", "ko", "پیش‌نویس یافت نشد.");
  const p = plateforme(v.plateforme);
  if (!p || p.mode !== "manuel") retourner("/admin/distribution", "ko", "این کانال از API رسمی استفاده می‌کند.");
  const article = lireArticle(v.articleSlug, true);
  if (!article || empreinteArticle(article) !== v.revision) {
    retourner("/admin/distribution", "ko", "مقاله اصلی تغییر کرده است؛ نسخه تازه‌ای تولید کنید.");
  }
  const externalUrl = texte(fd, "externalUrl");
  if (externalUrl && !/^https:\/\//i.test(externalUrl)) retourner("/admin/distribution", "ko", "نشانی انتشار باید با https:// شروع شود.");
  modifierVariante(id, { etat: "publie", publieLe: new Date().toISOString(), externalUrl, erreur: undefined });
  revalidatePath("/admin/distribution");
  retourner("/admin/distribution", "ok", "انتشار دستی ثبت شد.");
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
