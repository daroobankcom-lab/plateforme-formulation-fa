"use server";

import { revalidatePath } from "next/cache";
import { notFound } from "next/navigation";
import { redirect } from "next/navigation";
import { cookies, headers } from "next/headers";
import {
  creerJetonAdmin,
  identifiantsAdminValides,
  revoquerJetonAdmin,
  verifierJetonAdmin,
  NOM_COOKIE_ADMIN,
  DUREE_COOKIE_ADMIN,
} from "@/lib/auth";
import { CHEMIN_CONNEXION_ADMIN } from "@/lib/auth";
import { modifierJson, num, slugifier } from "@/lib/store";
import {
  marquerMessageLu as marquerMessageLuBdd,
  supprimerMessage as supprimerMessageBdd,
} from "@/lib/messages";
import { ipClient, tentative, reinitialiser } from "@/lib/rate-limit";
import { verifierDefi } from "@/lib/captcha-admin";
import { lireArticle, lireCoursParSlug, lireLivre, lireLivres, lireTousArticles, slugLibreLivre, urlSlugCours, type Article, type BlocArticle, type Livre } from "@/lib/catalog";
import { enregistrerFichier } from "@/lib/files";
import { definirVideo, retirerVideo, definirLibrary } from "@/lib/videos";
import { empreinteArticle, genererVariante, lireVariantes, modifierVariante, plateforme, publierVariante } from "@/lib/distribution";
import { envoyerEmailLibre, enregistrerEmailEnvoye } from "@/lib/email";

/* اکشن‌های پنل مدیریت — هر تغییری ابتدا نشست مدیر را بررسی می‌کند. */

async function exigerAdmin(): Promise<string> {
  const jar = await cookies();
  const u = verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  if (!u) notFound(); // pas de redirection : l'URL de connexion reste discrète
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
  // « /admin/videos?cours=… » contient déjà un « ? » : sans ce test, le
  // message atterrit dans la valeur de cours et la page ne le voit pas.
  const sep = chemin.includes("?") ? "&" : "?";
  redirect(chemin + sep + "etat=" + etat + "&message=" + encodeURIComponent(message));
}

/* --------------------------------- نشست --------------------------------- */

export async function connexionAdmin(fd: FormData): Promise<void> {
  const utilisateur = texte(fd, "utilisateur").slice(0, 120);
  const motDePasse = texte(fd, "motDePasse");

  // --- Protection prioritaire de l'espace d'administration -------------
  // Sans limite, un attaquant pouvait tester des milliers de mots de passe
  // (force brute). Règle : 5 essais / 10 min par IP, puis blocage 30 min,
  // et une seconde limite propre au nom d'utilisateur visé.
  const ip = ipClient(await headers());
  const parIp = tentative("admin-login", ip);
  // Clé sur le nom d'utilisateur SEUL (sans l'IP) : un attaquant qui
  // distribue ses requêtes sur plusieurs adresses reste bloqué.
  const parCompte = tentative("admin-login", "compte:" + utilisateur.toLowerCase());
  if (!parIp.ok || !parCompte.ok) {
    const attente = Math.max(parIp.reessayerDans, parCompte.reessayerDans);
    console.warn(
      `[securite] Connexion admin bloquée (ip=${ip}, utilisateur="${utilisateur}") — réessai dans ${attente}s`,
    );
    retourner(
      CHEMIN_CONNEXION_ADMIN,
      "ko",
      `تلاش‌های زیادی انجام شد. لطفاً ${Math.ceil(attente / 60)} دقیقه دیگر امتحان کنید.`,
    );
  }

  // --- کپچای خودساخت : پیش از هر بررسی رمز ---------------------------------
  // توکن امضادارِ یک‌بارمصرف است؛ پاسخ در فرم نیست و در سرور با HMAC تطبیق
  // داده می‌شود. شکست = پیام عمومی (بدون افشای علت) + چالش تازه در بازگشت.
  const verdictCaptcha = verifierDefi(texte(fd, "captchaToken"), texte(fd, "captchaReponse"));
  if (!verdictCaptcha.ok) {
    console.warn(`[securite] Captcha admin échoué (${verdictCaptcha.raison}; ip=${ip})`);
    retourner(
      CHEMIN_CONNEXION_ADMIN,
      "ko",
      "پاسخ امنیتی نادرست است — عبارت تصویر را دوباره حل کنید یا عبارت جدید بگیرید.",
    );
  }

  if (!identifiantsAdminValides(utilisateur, motDePasse)) {
    console.warn(
      `[securite] Échec de connexion admin (ip=${ip}, utilisateur="${utilisateur}")`,
    );
    retourner(CHEMIN_CONNEXION_ADMIN, "ko", "نام کاربری یا رمز عبور نادرست است.");
  }

  // Réussite : on remet les compteurs à zéro.
  reinitialiser("admin-login", ip);
  reinitialiser("admin-login", "compte:" + utilisateur.toLowerCase());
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
  // Révocation serveur : le jeton ne reste pas valide 8 h après la sortie.
  revoquerJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value);
  jar.delete(NOM_COOKIE_ADMIN);
  redirect("/");
}

/* --------------------------------- کتاب‌ها --------------------------------- */

export async function enregistrerLivreAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();

  const slugInitial = texte(fd, "slug");
  const titre = texte(fd, "titre");
  if (titre.length < 3) retourner("/admin/books", "ko", "عنوان کتاب باید حداقل ۳ کاراکتر باشد.");

  const existant = slugInitial ? lireLivre(slugInitial) : null;
  const slug = existant ? existant.slug : slugLibreLivre(titre);
  // Le slug d'URL est distinct de l'identifiant historique utilisé par les
  // achats et téléchargements. On le fige après publication pour éviter une
  // modification d'URL sans redirection permanente correspondante.
  const urlSlug = existant ? existant.urlSlug || existant.slug : texte(fd, "urlSlug");
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(urlSlug)) {
    retourner("/admin/books", "ko", "آدرس عمومی باید به انگلیسی و فقط با حروف کوچک، عدد و خط تیره باشد.");
  }
  const conflitUrl = lireLivres().find(
    (l) => l.slug !== slug && ((l.urlSlug || l.slug) === urlSlug || l.slug === urlSlug),
  );
  if (conflitUrl) retourner("/admin/books", "ko", "این آدرس عمومی برای کتاب دیگری استفاده شده است.");

  const livre: Livre = {
    slug,
    urlSlug,
    titre,
    sousTitre: texte(fd, "sousTitre"),
    auteur: texte(fd, "auteur") || "گروه آموزشی زیبولوژی",
    resume: texte(fd, "resume"),
    description: texte(fd, "description"),
    sommaire: texte(fd, "sommaire")
      .split("\n")
      .map((l) => l.replace(/^[-•]\s*/, "").trim())
      .filter((l) => l.length > 0),
    // Prix facultatif : un champ vide ne crée pas un prix à 0.
    ...(texte(fd, "prix").trim() ? { prix: nombre(fd, "prix", 0) } : {}),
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

  // Écriture ATOMIQUE du catalogue (fichier temporaire + renommage).
  modifierJson<Livre[]>("books.json", [], (tous) => {
    const i = tous.findIndex((l) => l.slug === slug);
    if (i >= 0) tous[i] = livre;
    else tous.push(livre);
    return tous;
  });

  revalidatePath("/admin/books");
  revalidatePath("/books");
  revalidatePath(`/books/${urlSlug}`);
  retourner("/admin/books", "ok", existant ? "کتاب به‌روزرسانی شد." : "کتاب ایجاد شد.");
}

export async function basculerPublicationLivre(fd: FormData): Promise<void> {
  await exigerAdmin();
  const slug = texte(fd, "slug");
  const livre = lireLivre(slug);
  if (!livre) retourner("/admin/books", "ko", "کتاب یافت نشد.");

  modifierJson<Livre[]>("books.json", [], (tous) =>
    tous.map((l) => (l.slug === slug ? { ...l, publie: !l.publie, maj: new Date().toISOString() } : l)),
  );
  revalidatePath("/admin/books");
  revalidatePath("/books");
  retourner("/admin/books", "ok", livre.publie ? "کتاب از فروش برداشته شد." : "کتاب منتشر شد.");
}

export async function supprimerLivreAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const slug = texte(fd, "slug");
  if (!lireLivre(slug)) retourner("/admin/books", "ko", "کتاب یافت نشد.");
  // Les achats déjà enregistrés ne sont PAS supprimés : on retire
  // uniquement le livre du catalogue (comportement conservé).
  modifierJson<Livre[]>("books.json", [], (tous) => tous.filter((l) => l.slug !== slug));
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
    auteur: texte(fd, "auteur") || "گروه آموزشی زیبولوژی",
    extrait: texte(fd, "extrait"), image: null,
    blocs: blocsDepuisTexte(contenu), publie: texte(fd, "publie") === "on",
  };
  // articles.json pèse ~4,8 Mo : l'écriture reste atomique, et la lecture
  // suivante est servie depuis le cache invalidé par cette écriture.
  modifierJson<Article[]>("articles.json", [], (liste) => {
    const index = liste.findIndex((a) => a.slug === slug);
    if (index >= 0) liste[index] = article;
    else liste.unshift(article);
    return liste;
  });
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

/** Marque un message de contact comme lu (ou non lu) depuis la boîte de réception. */
export async function marquerMessageLu(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  /* `lu=1` → marquer comme lu ; `lu=0` → remettre en non lu. */
  const valeur = texte(fd, "lu") === "1";
  await marquerMessageLuBdd(id, valeur);
  revalidatePath("/admin/messages");
  revalidatePath("/admin");
  retourner("/admin/messages", "ok", valeur ? "پیام خوانده‌شده علامت خورد." : "پیام به «خوانده‌نشده» بازگشت.");
}

/** Supprime définitivement un message de contact. */
export async function supprimerMessage(fd: FormData): Promise<void> {
  await exigerAdmin();
  const id = texte(fd, "id");
  if (!id) retourner("/admin/messages", "ko", "شناسهٔ پیام نامعتبر است.");
  await supprimerMessageBdd(id);
  revalidatePath("/admin/messages");
  revalidatePath("/admin");
  retourner("/admin/messages", "ok", "پیام حذف شد.");
}


/* ------------------------------- Vidéos (Bunny Stream) ------------------------------- */

export async function enregistrerVideoAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const cours = texte(fd, "cours");
  const lecon = Number(texte(fd, "lecon"));
  const retour = "/admin/videos" + (cours ? "?cours=" + encodeURIComponent(cours) : "");
  if (!cours || !Number.isInteger(lecon) || lecon < 1) {
    retourner(retour, "ko", "دوره یا شمارهٔ درس نامعتبر است.");
  }
  const duree = nombre(fd, "duree", 0);
  const res = definirVideo(cours, lecon, texte(fd, "video"), duree > 0 ? duree : undefined);
  if (!res.ok) retourner(retour, "ko", res.message);
  const coursPublic = lireCoursParSlug(cours);
  if (coursPublic) revalidatePath(`/video-cosmetic-formulation-courses/${urlSlugCours(coursPublic)}/learn`);
  retourner(retour, "ok", `ویدیوی درس ${num(lecon)} ذخیره شد.`);
}

export async function retirerVideoAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const cours = texte(fd, "cours");
  const lecon = Number(texte(fd, "lecon"));
  const retour = "/admin/videos" + (cours ? "?cours=" + encodeURIComponent(cours) : "");
  if (!cours || !Number.isInteger(lecon) || lecon < 1) {
    retourner(retour, "ko", "دوره یا شمارهٔ درس نامعتبر است.");
  }
  retirerVideo(cours, lecon);
  const coursPublic = lireCoursParSlug(cours);
  if (coursPublic) revalidatePath(`/video-cosmetic-formulation-courses/${urlSlugCours(coursPublic)}/learn`);
  retourner(retour, "ok", `ویدیوی درس ${num(lecon)} حذف شد.`);
}

export async function enregistrerLibraryAdmin(fd: FormData): Promise<void> {
  await exigerAdmin();
  const cours = texte(fd, "cours");
  const retour = "/admin/videos" + (cours ? "?cours=" + encodeURIComponent(cours) : "");
  if (!cours) retourner(retour, "ko", "دوره نامعتبر است.");
  const res = definirLibrary(cours, texte(fd, "library"));
  if (!res.ok) retourner(retour, "ko", res.message);
  retourner(retour, "ok", "شناسهٔ کتابخانهٔ Bunny ذخیره شد.");
}


/* --------------------------------- ایمیل‌ها --------------------------------- */

/* ارسال ایمیل از پنل مدیریت با سرویس اختصاصی سایت (lib/email.ts).
   فرم: /admin/emails — گیرنده، موضوع، متن. هر ارسال در تاریخچهٔ
   emails_envoyes ثبت می‌شود؛ سقف نرخِ «admin-email» هم ضد سوءاستفادهٔ
   نشست مدیر فعال است (۱۰ ارسال / ۱۰ دقیقه + قفل ۱۰ دقیقه‌ای). */
export async function envoyerEmailAdmin(fd: FormData): Promise<void> {
  const utilisateur = await exigerAdmin();

  const destinataire = texte(fd, "destinataire").trim().toLowerCase();
  const sujet = texte(fd, "sujet");
  const texteBrut = texte(fd, "texte");

  if (!/^[^\s@]{1,64}@[^\s@]{2,}\.[^\s@]{2,}$/.test(destinataire)) {
    retourner("/admin/emails", "ko", "نشانی ایمیل گیرنده معتبر نیست.");
  }
  if (sujet.trim().length < 3) {
    retourner("/admin/emails", "ko", "موضوع ایمیل باید حداقل ۳ نویسه باشد.");
  }
  if (texteBrut.trim().length < 3) {
    retourner("/admin/emails", "ko", "متن ایمیل نمی‌تواند خالی باشد.");
  }

  // سقف ارسال — جدا از نشست/ایمیل، برای هر مدیر.
  const jarHeaders = await headers();
  const limite = tentative("admin-email", utilisateur + ":" + ipClient(jarHeaders));
  if (!limite.ok) {
    retourner("/admin/emails", "ko", "تعداد ارسال‌های شما در ۱۰ دقیقهٔ گذشته بیش از حد مجاز است؛ کمی بعد دوباره تلاش کنید.");
  }

  const resultat = await envoyerEmailLibre(destinataire, sujet, texteBrut);

  await enregistrerEmailEnvoye({
    destinataire,
    sujet: sujet.trim().slice(0, 150),
    instant: Date.now(),
    statut: resultat.ok ? "envoye" : "echec",
    ...(resultat.ok ? {} : { erreur: resultat.erreur }),
  }).catch((e) => {
    // شکستِ ثبتِ تاریخچه نباید ارسالِ موفق را به خطا بکشاند.
    console.error("[admin/emails] ثبت تاریخچه شکست خورد :", e instanceof Error ? e.message : e);
  });

  if (!resultat.ok) {
    retourner("/admin/emails", "ko", resultat.erreur);
  }
  revalidatePath("/admin/emails");
  retourner("/admin/emails", "ok", "ایمیل به " + destinataire + " ارسال شد.");
}
