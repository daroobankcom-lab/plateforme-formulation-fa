# Espace de cours (LMS) — architecture

Route privée par cours : `/courses/[slug]/espace` (tableau de bord) et
`/courses/[slug]/espace/[n]` (leçon n). Réservée aux acheteurs, vérifiée
côté serveur — même règle que le téléchargement des livres.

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

- `/account` : la carte d'un cours acheté est un lien plein `/courses/slug/espace`.
- Fiche de cours : bandeau « ثبت‌نام کرده‌اید » + bouton d'entrée (`components/DejaInscrit.tsx`, vérification client via `/api/account` ; la vraie garde reste serveur).
- Bouton « Acheter » (cours) : redirection immédiate vers l'espace après achat.

## État du contenu rédigé

Pôle 1 : `pre-formulation-design-strategie` (8 leçons),
`humectants-hydratation-cutanee` (4 leçons). À compléter cours par cours —
le repli assure la continuité pendant la rédaction.
