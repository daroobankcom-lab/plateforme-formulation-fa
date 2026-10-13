import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import type { Article } from "./catalog";
import { DATA_DIR, assurerData, lireJson } from "./store";

export type ModePublication = "api" | "manuel";
export type EtatDiffusion = "a_generer" | "brouillon" | "approuve" | "publie" | "echec";

export type Plateforme = {
  id: string;
  nom: string;
  mode: ModePublication;
  format: "article" | "reseau" | "message" | "reponse";
  limite: number;
  env?: string[];
  aide: string;
};

/** 24 destinations. Les plateformes sans API publique fiable restent volontairement assistées. */
export const PLATEFORMES: Plateforme[] = [
  { id: "telegram", nom: "Telegram", mode: "api", format: "message", limite: 3500, env: ["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"], aide: "Bot API officiel, canal où le bot est administrateur." },
  { id: "hubspot", nom: "HubSpot Blog", mode: "api", format: "article", limite: 8000, env: ["HUBSPOT_ACCESS_TOKEN", "HUBSPOT_CONTENT_GROUP_ID"], aide: "Crée un brouillon via l’API CMS officielle." },
  { id: "wordpress", nom: "WordPress", mode: "api", format: "article", limite: 8000, env: ["WORDPRESS_API_URL", "WORDPRESS_USERNAME", "WORDPRESS_APP_PASSWORD"], aide: "REST API WordPress; publication initiale en brouillon." },
  { id: "linkedin", nom: "LinkedIn", mode: "api", format: "reseau", limite: 2800, env: ["LINKEDIN_ACCESS_TOKEN", "LINKEDIN_AUTHOR_URN"], aide: "Posts API officielle; droits LinkedIn requis." },
  { id: "mastodon", nom: "Mastodon", mode: "api", format: "reseau", limite: 450, env: ["MASTODON_BASE_URL", "MASTODON_ACCESS_TOKEN"], aide: "API statuses officielle avec clé d’idempotence." },
  { id: "bluesky", nom: "Bluesky", mode: "api", format: "reseau", limite: 260, env: ["BLUESKY_IDENTIFIER", "BLUESKY_APP_PASSWORD"], aide: "API AT Protocol officielle." },
  { id: "devto", nom: "DEV Community", mode: "api", format: "article", limite: 8000, env: ["DEVTO_API_KEY"], aide: "API officielle; URL canonique de l’original conservée." },
  { id: "discord", nom: "Discord", mode: "api", format: "message", limite: 1800, env: ["DISCORD_WEBHOOK_URL"], aide: "Webhook de canal Discord." },
  { id: "slack", nom: "Slack", mode: "api", format: "message", limite: 3000, env: ["SLACK_WEBHOOK_URL"], aide: "Webhook entrant Slack." },
  { id: "medium", nom: "Medium", mode: "manuel", format: "article", limite: 8000, aide: "Export/copie contrôlée; aucune nouvelle intégration API n’est présumée." },
  { id: "quora", nom: "Quora", mode: "manuel", format: "reponse", limite: 5000, aide: "Réponse utile à copier manuellement; pas d’automatisation navigateur." },
  { id: "virgool", nom: "Virgool ویرگول", mode: "manuel", format: "article", limite: 7000, aide: "Publication persane assistée, puis enregistrement de l’URL." },
  { id: "substack", nom: "Substack", mode: "manuel", format: "article", limite: 7000, aide: "Copie vers un brouillon de newsletter." },
  { id: "hashnode", nom: "Hashnode", mode: "manuel", format: "article", limite: 7000, aide: "Export prêt pour l’éditeur; API activable après validation du compte." },
  { id: "facebook", nom: "Facebook Page", mode: "manuel", format: "reseau", limite: 3000, aide: "Copie vers Meta Business Suite; connexion API à autoriser séparément." },
  { id: "instagram", nom: "Instagram", mode: "manuel", format: "reseau", limite: 2000, aide: "Légende prête à copier; média public obligatoire pour l’API." },
  { id: "threads", nom: "Threads", mode: "manuel", format: "reseau", limite: 450, aide: "Texte court prêt à publier après validation." },
  { id: "x", nom: "X / Twitter", mode: "manuel", format: "reseau", limite: 250, aide: "Publication manuelle afin d’éviter de dépendre d’un niveau API payant." },
  { id: "reddit", nom: "Reddit", mode: "manuel", format: "reponse", limite: 5000, aide: "Adapter aux règles de chaque communauté avant publication." },
  { id: "pinterest", nom: "Pinterest", mode: "manuel", format: "reseau", limite: 450, aide: "Titre, description et lien prêts; visuel requis." },
  { id: "tumblr", nom: "Tumblr", mode: "manuel", format: "article", limite: 5000, aide: "Brouillon à copier dans l’éditeur Tumblr." },
  { id: "blogger", nom: "Blogger", mode: "manuel", format: "article", limite: 7000, aide: "Export HTML prêt; OAuth Google à configurer séparément." },
  { id: "ghost", nom: "Ghost", mode: "manuel", format: "article", limite: 7000, aide: "Export prêt pour Ghost; clé Admin API non stockée dans l’interface." },
  { id: "newsletter", nom: "Newsletter / Email", mode: "manuel", format: "message", limite: 4500, aide: "Version newsletter compatible avec votre outil d’envoi." },
];

export type Variante = {
  id: string;
  articleSlug: string;
  revision: string;
  plateforme: string;
  titre: string;
  corps: string;
  hashtags: string[];
  urlSource: string;
  etat: EtatDiffusion;
  creeLe: string;
  majLe: string;
  approuveLe?: string;
  publieLe?: string;
  externalId?: string;
  externalUrl?: string;
  erreur?: string;
  provenance: { passerelle: "OmniRoute"; alias: string; format: string };
};

const FICHIER = "distribution.json";
const chemin = () => path.join(DATA_DIR, FICHIER);

function lire(): Variante[] { return lireJson<Variante[]>(FICHIER, []); }

function ecrireAtomique(valeur: Variante[]): void {
  assurerData();
  const cible = chemin();
  const tmp = cible + ".tmp";
  fs.writeFileSync(tmp, JSON.stringify(valeur, null, 2), "utf8");
  fs.renameSync(tmp, cible);
}

export function lireVariantes(articleSlug?: string): Variante[] {
  const liste = lire();
  return (articleSlug ? liste.filter((v) => v.articleSlug === articleSlug) : liste)
    .sort((a, b) => b.majLe.localeCompare(a.majLe));
}

export function plateforme(id: string): Plateforme | null {
  return PLATEFORMES.find((p) => p.id === id) || null;
}

export function configurationPlateforme(p: Plateforme): { prete: boolean; manquants: string[] } {
  const manquants = (p.env || []).filter((k) => !process.env[k]?.trim());
  return { prete: p.mode === "manuel" || manquants.length === 0, manquants };
}

export function texteArticle(article: Article): string {
  return article.blocs
    .filter((b) => b.t !== "img")
    .map((b) => (b.t === "ul" ? b.items.map((x) => "- " + x).join("\n") : "c" in b ? b.c : ""))
    .filter(Boolean)
    .join("\n\n");
}

export function urlArticle(slug: string): string {
  const base = (process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3000").replace(/\/$/, "");
  return `${base}/blog/${encodeURIComponent(slug)}`;
}

export function empreinteArticle(article: Article): string {
  return crypto.createHash("sha256").update(JSON.stringify(article)).digest("hex").slice(0, 16);
}

function extraireJson(brut: string): unknown {
  const nettoye = brut.replace(/^```(?:json)?\s*/i, "").replace(/\s*```$/, "").trim();
  const debut = nettoye.indexOf("{");
  const fin = nettoye.lastIndexOf("}");
  if (debut < 0 || fin <= debut) throw new Error("OmniRoute n’a pas renvoyé un objet JSON.");
  return JSON.parse(nettoye.slice(debut, fin + 1));
}

export async function genererVariante(article: Article, plateformeId: string): Promise<Variante> {
  const p = plateforme(plateformeId);
  if (!p) throw new Error("Plateforme inconnue.");
  const base = (process.env.OMNIROUTE_BASE_URL || "http://omniroute:20128").replace(/\/$/, "");
  const cle = process.env.OMNIROUTE_API_KEY?.trim();
  const alias = process.env.OMNIROUTE_MODEL_ALIAS?.trim() || "fa-editorial";
  if (!cle) throw new Error("OMNIROUTE_API_KEY n’est pas configurée.");
  const source = urlArticle(article.slug);
  const instructions = `Tu es un éditeur persan rigoureux. À partir de l’article source uniquement, produis une variante en persan pour ${p.nom}.
Format: ${p.format}. Longueur maximale stricte: ${p.limite} caractères pour le corps.
Le texte doit être autonome, naturel, RTL, utile, et se terminer par une invitation sobre à lire la source.
N’invente aucune étude, dose, promesse médicale, règle de sécurité ou donnée absente. Conserve les avertissements. Ne duplique pas l’article complet.
Réponds uniquement en JSON valide: {"titre":"...","corps":"...","hashtags":["..."]}.
L’URL source à inclure exactement est: ${source}`;
  const controleur = new AbortController();
  const minuteur = setTimeout(() => controleur.abort(), 90_000);
  try {
    const rep = await fetch(`${base}/v1/chat/completions`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: `Bearer ${cle}` },
      body: JSON.stringify({
        model: alias,
        temperature: 0.25,
        messages: [
          { role: "system", content: instructions },
          { role: "user", content: `عنوان: ${article.titre}\nخلاصه: ${article.extrait}\n\nمتن مقاله:\n${texteArticle(article)}` },
        ],
      }),
      signal: controleur.signal,
      cache: "no-store",
    });
    const payload = await rep.json().catch(() => ({})) as any;
    if (!rep.ok) throw new Error(`OmniRoute (${rep.status}): ${payload?.error?.message || "erreur de génération"}`);
    const brut = payload?.choices?.[0]?.message?.content;
    if (typeof brut !== "string") throw new Error("Réponse OmniRoute vide.");
    const o = extraireJson(brut) as any;
    const titre = typeof o?.titre === "string" ? o.titre.trim().slice(0, 180) : "";
    let corps = typeof o?.corps === "string" ? o.corps.trim() : "";
    if (!titre || !corps) throw new Error("Réponse OmniRoute incomplète.");
    if (!corps.includes(source)) corps += `\n\n${source}`;
    if (corps.length > p.limite + source.length + 5) corps = corps.slice(0, Math.max(80, p.limite - source.length - 5)).trimEnd() + `…\n${source}`;
    const hashtags = Array.isArray(o?.hashtags) ? o.hashtags.filter((x: unknown) => typeof x === "string").slice(0, 8) : [];
    const maintenant = new Date().toISOString();
    const revision = empreinteArticle(article);
    const v: Variante = {
      id: crypto.randomUUID(), articleSlug: article.slug, revision, plateforme: p.id,
      titre, corps, hashtags, urlSource: source, etat: "brouillon", creeLe: maintenant, majLe: maintenant,
      provenance: { passerelle: "OmniRoute", alias, format: "fa-distribution-v1" },
    };
    const autres = lire().filter((x) => !(x.articleSlug === article.slug && x.revision === revision && x.plateforme === p.id));
    ecrireAtomique([v, ...autres]);
    return v;
  } finally { clearTimeout(minuteur); }
}

export function modifierVariante(id: string, patch: Partial<Pick<Variante, "titre" | "corps" | "etat" | "externalId" | "externalUrl" | "erreur" | "approuveLe" | "publieLe">>): Variante {
  let resultat: Variante | null = null;
  const liste = lire().map((v) => {
    if (v.id !== id) return v;
    resultat = { ...v, ...patch, majLe: new Date().toISOString() };
    return resultat;
  });
  if (!resultat) throw new Error("Brouillon introuvable.");
  ecrireAtomique(liste);
  return resultat;
}

function echapperHtml(texte: string): string {
  return texte.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/\"/g, "&quot;").replace(/'/g, "&#39;");
}

function htmlDepuisTexte(texte: string): string {
  return `<p>${echapperHtml(texte).replace(/\n\n/g, "</p><p>").replace(/\n/g, "<br>")}</p>`;
}

function entetesJson(token?: string): Record<string, string> {
  return { "Content-Type": "application/json", ...(token ? { Authorization: `Bearer ${token}` } : {}) };
}

async function requete(url: string, init: RequestInit): Promise<any> {
  const rep = await fetch(url, { ...init, cache: "no-store", signal: AbortSignal.timeout(45_000) });
  const texte = await rep.text();
  let corps: any = {};
  try { corps = texte ? JSON.parse(texte) : {}; } catch { corps = { texte }; }
  if (!rep.ok) throw new Error(`API ${rep.status}: ${corps?.message || corps?.error || corps?.texte || "échec"}`.slice(0, 500));
  return corps;
}

export async function publierVariante(v: Variante): Promise<{ id?: string; url?: string }> {
  if (v.etat !== "approuve") throw new Error("Le brouillon doit être approuvé avant publication.");
  const p = plateforme(v.plateforme);
  if (!p || p.mode !== "api") throw new Error("Cette destination utilise la publication manuelle assistée.");
  const cfg = configurationPlateforme(p);
  if (!cfg.prete) throw new Error("Configuration manquante: " + cfg.manquants.join(", "));
  const texte = `${v.corps}${v.hashtags.length ? "\n\n" + v.hashtags.map((h) => h.startsWith("#") ? h : "#" + h.replace(/\s+/g, "")).join(" ") : ""}`;
  if (p.id === "telegram") {
    const o = await requete(`https://api.telegram.org/bot${process.env.TELEGRAM_BOT_TOKEN}/sendMessage`, { method: "POST", headers: entetesJson(), body: JSON.stringify({ chat_id: process.env.TELEGRAM_CHAT_ID, text: texte, disable_web_page_preview: false }) });
    return { id: String(o.result?.message_id || ""), url: undefined };
  }
  if (p.id === "mastodon") {
    const o = await requete(`${process.env.MASTODON_BASE_URL!.replace(/\/$/, "")}/api/v1/statuses`, { method: "POST", headers: { ...entetesJson(process.env.MASTODON_ACCESS_TOKEN), "Idempotency-Key": v.id }, body: JSON.stringify({ status: texte, language: "fa" }) });
    return { id: o.id, url: o.url };
  }
  if (p.id === "discord" || p.id === "slack") {
    const url = p.id === "discord" ? process.env.DISCORD_WEBHOOK_URL! : process.env.SLACK_WEBHOOK_URL!;
    const o = await requete(url, { method: "POST", headers: entetesJson(), body: JSON.stringify(p.id === "discord" ? { content: texte } : { text: texte }) });
    return { id: o.id };
  }
  if (p.id === "devto") {
    const o = await requete("https://dev.to/api/articles", { method: "POST", headers: { ...entetesJson(), "api-key": process.env.DEVTO_API_KEY! }, body: JSON.stringify({ article: { title: v.titre, body_markdown: texte, published: false, canonical_url: v.urlSource, tags: v.hashtags.slice(0, 4).map((x) => x.replace(/^#/, "")) } }) });
    return { id: String(o.id), url: o.url };
  }
  if (p.id === "wordpress") {
    const auth = Buffer.from(`${process.env.WORDPRESS_USERNAME}:${process.env.WORDPRESS_APP_PASSWORD}`).toString("base64");
    const o = await requete(`${process.env.WORDPRESS_API_URL!.replace(/\/$/, "")}/wp-json/wp/v2/posts`, { method: "POST", headers: { ...entetesJson(), Authorization: `Basic ${auth}` }, body: JSON.stringify({ title: v.titre, content: htmlDepuisTexte(texte), excerpt: v.corps.slice(0, 280), status: "draft" }) });
    return { id: String(o.id), url: o.link };
  }
  if (p.id === "hubspot") {
    const o = await requete("https://api.hubapi.com/cms/v3/blogs/posts", { method: "POST", headers: entetesJson(process.env.HUBSPOT_ACCESS_TOKEN), body: JSON.stringify({ name: v.titre, htmlTitle: v.titre, postBody: htmlDepuisTexte(texte), metaDescription: v.corps.slice(0, 155), contentGroupId: process.env.HUBSPOT_CONTENT_GROUP_ID, state: "DRAFT" }) });
    return { id: String(o.id), url: o.url };
  }
  if (p.id === "linkedin") {
    const o = await requete("https://api.linkedin.com/rest/posts", { method: "POST", headers: { ...entetesJson(process.env.LINKEDIN_ACCESS_TOKEN), "LinkedIn-Version": process.env.LINKEDIN_API_VERSION || "202609", "X-Restli-Protocol-Version": "2.0.0" }, body: JSON.stringify({ author: process.env.LINKEDIN_AUTHOR_URN, commentary: texte, visibility: "PUBLIC", distribution: { feedDistribution: "MAIN_FEED", targetEntities: [], thirdPartyDistributionChannels: [] }, lifecycleState: "PUBLISHED", isReshareDisabledByAuthor: false }) });
    return { id: o.id };
  }
  if (p.id === "bluesky") {
    const base = (process.env.BLUESKY_PDS_URL || "https://bsky.social").replace(/\/$/, "");
    const session = await requete(`${base}/xrpc/com.atproto.server.createSession`, { method: "POST", headers: entetesJson(), body: JSON.stringify({ identifier: process.env.BLUESKY_IDENTIFIER, password: process.env.BLUESKY_APP_PASSWORD }) });
    const o = await requete(`${base}/xrpc/com.atproto.repo.createRecord`, { method: "POST", headers: entetesJson(session.accessJwt), body: JSON.stringify({ repo: session.did, collection: "app.bsky.feed.post", record: { $type: "app.bsky.feed.post", text: texte, langs: ["fa"], createdAt: new Date().toISOString() } }) });
    return { id: o.uri, url: `https://bsky.app/profile/${session.handle}/post/${String(o.uri).split("/").pop()}` };
  }
  throw new Error("Connecteur non implémenté.");
}
