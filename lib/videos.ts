// lib/videos.ts — vidéos des leçons (Bunny Stream), réglées depuis l'admin.
//
// Données : `data/course-videos.json` (fichier local, gitignoré comme les
// autres données) :
//   { "<slug du cours>": {
//       "libraryId": "12345",
//       "videos": { "1": { "embed": "https://iframe.mediadelivery.net/embed/12345/<guid>",
//                          "dureeMin": 30, "titre": "titre facultatif" } } } }
//
// L'administrateur saisit au choix : l'URL d'intégration complète,
// « libraryId/videoId », ou le seul GUID de la vidéo quand le cours possède
// une bibliothèque par défaut. Toute entrée est validée contre la liste des
// hôtes Bunny autorisés en https — aucun iframe arbitraire n'entre en base.

import { lireJson, modifierJson } from "./store";

export type VideoLecon = { embed: string; dureeMin?: number; titre?: string };
export type ReglageVideo = { libraryId?: string; videos: Record<string, VideoLecon> };
type BaseVideos = Record<string, ReglageVideo>;

const FICHIER = "course-videos.json";

/** Hôtes d'intégration vidéo autorisés (Bunny Stream / Videa). */
const HOTES_IFRAME = [
  /^https:\/\/iframe\.mediadelivery\.net\//i,
  /^https:\/\/[a-z0-9-]+\.mediadelivery\.net\//i,
  /^https:\/\/player\.bunny\.net\//i,
  /^https:\/\/iframe\.videa\.hu\//i,
  /^https:\/\/vz[a-z0-9-]+\.stream\.bunnycdn\.net\//i,
];

const GUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const NUM = /^[0-9]+$/;

export function embedValide(url: string): boolean {
  return typeof url === "string" && HOTES_IFRAME.some((re) => re.test(url));
}

/** Met en forme la saisie admin ; renvoie { embed } ou { error } (message affiché tel quel). */
export function normaliserEntree(brut: string, libraryDefaut?: string): { embed?: string; error?: string } {
  const texte = (brut || "").trim();
  if (!texte) return { error: "برای افزودن ویدیو، پیوند جاسازی یا شناسهٔ ویدیو را وارد کنید." };

  if (/^https:\/\//i.test(texte)) {
    if (!embedValide(texte)) {
      return { error: "تنها پیوندهای Bunny (mediadelivery.net، bunny.net، bunnycdn.net، videa.hu) با https مجازند." };
    }
    return { embed: texte };
  }

  const deuxChamps = texte.split("/").map((s) => s.trim()).filter(Boolean);
  if (deuxChamps.length === 2 && NUM.test(deuxChamps[0]) && GUID.test(deuxChamps[1])) {
    return { embed: `https://iframe.mediadelivery.net/embed/${deuxChamps[0]}/${deuxChamps[1]}` };
  }

  if (GUID.test(texte)) {
    const lib = (libraryDefaut || "").trim();
    if (!NUM.test(lib)) return { error: "شناسهٔ ویدیو وارد شد، اما شناسهٔ کتابخانهٔ Bunny برای این دوره تنظیم نشده است." };
    return { embed: `https://iframe.mediadelivery.net/embed/${lib}/${texte}` };
  }

  return { error: "قالب ناشناخته: پیوند جاسازیِ https، «کتابخانه/شناسهٔ ویدیو» یا شناسهٔ GUID را وارد کنید." };
}

export function lireReglage(slug: string): ReglageVideo {
  const base = lireJson<BaseVideos>(FICHIER, {});
  const r = base?.[slug];
  return {
    libraryId: r?.libraryId || undefined,
    videos: r?.videos && typeof r.videos === "object" ? r.videos : {},
  };
}

/** Vidéo d'une leçon, re-vérifiée à la lecture (aucun iframe non Bunny ne sort). */
/** Vidées re-validées à la lecture : un enregistrement corrompu à la main
    (ou une ancienne donnée) ne peut jamais produire d'iframe non autorisé. */
export function videosValides(slug: string): Record<string, VideoLecon> {
  const out: Record<string, VideoLecon> = {};
  for (const [k, v] of Object.entries(lireReglage(slug).videos || {})) {
    if (v && embedValide(v.embed)) out[k] = v;
  }
  return out;
}

export function videoDeLecon(slug: string, lecon: number): VideoLecon | null {
  return videosValides(slug)[String(lecon)] ?? null;
}

export function nbVideos(slug: string): number {
  return Object.keys(videosValides(slug)).length;
}

/** Minutes totales des vidéos configurées (toutes leçons confondues). */
export function minutesTotal(slug: string): number {
  return Object.values(videosValides(slug)).reduce((s, v) => s + (Number(v?.dureeMin) || 0), 0);
}

export function definirVideo(
  slug: string,
  lecon: number,
  entree: string,
  dureeMin?: number,
  titre?: string,
  libraryId?: string,
): { ok: true } | { ok: false; message: string } {
  const libFinale = (libraryId || "").trim() || lireReglage(slug).libraryId || "";
  const norm = normaliserEntree(entree, libFinale);
  if (norm.error || !norm.embed) return { ok: false, message: norm.error || " پیوند ساخته نشد." };

  modifierJson<BaseVideos>(FICHIER, {}, (cur) => {
    const base = cur && typeof cur === "object" ? cur : {};
    const reg: ReglageVideo = { ...(base[slug] || { videos: {} }), videos: { ...(base[slug]?.videos || {}) } };
    if (libFinale && NUM.test(libFinale)) reg.libraryId = libFinale;
    const entry: VideoLecon = { embed: norm.embed! };
    if (dureeMin && dureeMin > 0) entry.dureeMin = dureeMin;
    if (titre) entry.titre = titre;
    reg.videos[String(lecon)] = entry;
    return { ...base, [slug]: reg };
  });
  return { ok: true };
}

export function retirerVideo(slug: string, lecon: number): void {
  modifierJson<BaseVideos>(FICHIER, {}, (cur) => {
    const base = cur && typeof cur === "object" ? cur : {};
    const reg = base[slug];
    if (reg?.videos && reg.videos[String(lecon)]) {
      const videos = { ...reg.videos };
      delete videos[String(lecon)];
      base[slug] = { ...reg, videos };
    }
    return base;
  });
}

export function definirLibrary(slug: string, libraryId: string): { ok: true } | { ok: false; message: string } {
  const lib = (libraryId || "").trim();
  if (lib && !NUM.test(lib)) return { ok: false, message: "شناسهٔ کتابخانه باید فقط رقم باشد (از پیشخوان Bunny Stream)." };
  modifierJson<BaseVideos>(FICHIER, {}, (cur) => {
    const base = cur && typeof cur === "object" ? cur : {};
    const reg: ReglageVideo = { ...(base[slug] || { videos: {} }) };
    if (lib) reg.libraryId = lib;
    else delete reg.libraryId;
    reg.videos = reg.videos || {};
    return { ...base, [slug]: reg };
  });
  return { ok: true };
}
