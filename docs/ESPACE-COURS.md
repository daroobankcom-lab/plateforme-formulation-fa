# Espace de cours (LMS) — architecture

Route privée par cours : `/courses/{urlSlug}/learn` (tableau de bord) et
`/courses/{urlSlug}/learn/{lesson}` (leçon). Réservée aux acheteurs, vérifiée
côté serveur — même règle que le téléchargement des livres. L’identifiant
interne historique du cours reste la clé des achats, vidéos et progressions;
les anciennes routes françaises redirigent de façon permanente.

## Accès

`lib/espace.ts › accesEspace(slug)` :
1. cookie `auth_token` valide → email ; sinon l'anonyme est redirigé vers `/login?next=…` (le retour post-connexion est validé par `destinationSure()`).
2. connecté mais cours non acheté → redirigé vers la fiche `/courses/[slug]` (page d'achat).
3. acheté (tout parcours : bouton Acheter, panier/checkout, callback paiement) → accès ; `/api/progress` écrit la progression.
4. administrateur (`adm_session`) → aperçu lecture seule, badge « پیش‌نمایش مدیریتی ».

## Contenu des leçons

- **Rédigé** : `data/cours-lecons.json`, clé = slug du cours :
  ```jsonc
  { "<slug>": {
      "sources": ["références bibliographiques (affichées en fin d'espace)"],
      "modules": [
        { "titre": "facultatif — défaut = intitulé officiel du programme",
          "lecons": [
            { "titre": "…", "objectif": "…",
              "corps": [ { "t": "p|h|liste|note|video", "x": "…" } ],
              "aRetenir": ["…"], "questions": [ { "q": "…", "a": "…" } ] } ] } ] } }
  ```
  `corps.t = "video"` : l'URL est lue dans `<video controls>` (placer le
  fichier hors `public/`, derrière une route de streaming, ou une URL CDN
  compatible avec la CSP `media-src` si elle est durcie).
- **Repli automatique** : cours absent du fichier → une leçon par module du
  programme, texte pris aux sections éditoriales de la fiche
  (`data/cours-contenu.json`), + leçon de synthèse (travail pratique,
  équipements, ciblage des erreurs, objectifs, FAQ). Aucun cours du catalogue
  n'est donc vide.
- La leçon de synthèse est ajoutée dans les deux cas.

## Progression

`data/progress.json` (gitignoré) : `{ email: { slug: [numéros de leçons] } }`,
écriture atomique via `lib/store.ts`. L'API `POST /api/progress` valide
session + achat + borne 1..n avant écriture.

## Entrées dans l'espace

- `/account` : la carte d'un cours acheté est un lien plein `/courses/{urlSlug}/learn`.
- Fiche de cours : bandeau « ثبت‌نام کرده‌اید » + bouton d'entrée (`components/DejaInscrit.tsx`, vérification client via `/api/account` ; la vraie garde reste serveur).
- Bouton « Acheter » (cours) : redirection immédiate vers l'espace après achat.

**Nombre de leçons** = contenu étendu (`modules`) + leçon de synthèse. Pour
    éclater un cours de ۶–۷ h en ۱۲ leçons vidéo (~۳۰ min chacune) sans toucher
    Git : créer `data/cours-lecons.local.json` (donnée locale, gitignorée, même
    schéma) — le slug local écrase celui du dépôt ; puis brancher chaque vidéo
    dans l'admin (`/admin/videos`) sur le numéro de leçon correspondant.

## Vidéos (Bunny Stream)

- Réglage admin : `/admin/videos` — par cours, une vidéo par numéro de leçon.
  Saisies admises : URL d'intégration complète (`https://iframe.mediadelivery.net/embed/…`),
  `libraryId/videoId`, ou GUID seul si la Bibliothèque du cours est renseignée.
  Hôtes autorisés (validés à l'enregistrement **et** à la lecture) :
  `iframe.mediadelivery.net`, `*.mediadelivery.net`, `player.bunny.net`,
  `iframe.videa.hu`, `*.stream.bunnycdn.net`.
- Stockage : `data/course-videos.json` (gitignoré — donnée locale, jamais touchée
  par un pull/reset). Durée optionnelle par vidéo → affichée sur le tableau de
  bord (« ≈ ۳۰ دقیقه ») et cumulée (« مجموعاً ≈ … دقیقه »).
- Lecture : iframe 16/9 en tête de leçon, au-dessus du texte ; `title`
  accessible, `referrerPolicy=no-referrer`, `loading=lazy`. La progression
  (bouton « fait ») reste le mécanisme de séquencement : une leçon vidéo se
  marque faite après visionnage, et le tableau de bord propose « reprendre à
  la leçon n » — cours de ۶–۷ h ⇒ ۱۲ leçons vidéo de ~۳۰ min, sans autre
  structure à créer : les leçons existantes (rédigées ou de repli) servent de
  squelette.
- CSP : `frame-src` et `media-src` limités aux hôtes Bunny (next.config.ts).
  Activer « Domain restriction » côté Bunny sur le domaine du site pour que
  la vidéo ne se lise que depuis lui.

## État du contenu rédigé

Pôle 1 : `pre-formulation-design-strategie` (8 leçons),
`humectants-hydratation-cutanee` (4 leçons). À compléter cours par cours —
le repli assure la continuité pendant la rédaction.

## Le lecteur n'apparaît pas : checklist

1. **Le cadre vidéo est TOUJOURS visible** sur la page de leçon (à droite du
   texte en RTL, au-dessus sur mobile) : soit le lecteur, soit l'emplacement
   réservé « ویدیوی این درس ». Si aucun cadre n'apparaît, la version déployée
   date d'avant la PR « espace v2 » → `git pull` puis `docker compose up -d --build`.
2. **Vidéo configurée ≠ vidéo téléversée** : téléverser dans Bunny Stream ne
   suffit pas ; il faut coller le lien d'intégration (ou « Library/GUID », ou
   GUID seul après avoir réglé la Library ID du cours) dans `/admin/videos`,
   sur la ligne du bon numéro de leçon.
3. **Le numéro de leçon du formulaire admin = la clé de `videos`** : si un
   cours possède un fichier `data/cours-lecons.local.json` qui redéfinit le
   découpage, re-vérifier la correspondance leçon ↔ vidéo après modification.
4. **Bannière de confirmation** : après « اتصال », la page doit afficher
   « ویدیوی درس N ذخیره شد » en vert. (Un bug de double « ? » dans l'URL de
   retour masquait ce bandeau et ramenait au premier cours ; corrigé.)
5. **Domain restriction Bunny** : si l'iframe reste noir avec une URL valide,
   ajouter son domaine (dont `https://iframe.mediadelivery.net`) dans la
   configuration du média Bunny, et vérifier `frame-src`/`media-src` dans
   `next.config.ts` si l'hôte d'intégration diffère des trois par défaut.
