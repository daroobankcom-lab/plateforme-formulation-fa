# Migration des URL publiques en anglais — 22 octobre 2026

## Décision

Les chemins publics sont harmonisés en anglais, en minuscules et avec des tirets. Le contenu et l’interface restent en persan : seul le slug de l’URL change.

- Les 31 fiches de cours et les 55 fiches de livres ont désormais un champ `urlSlug` anglais.
- Les slugs historiques `slug` sont conservés comme identifiants internes, afin de ne pas casser les commandes, achats, téléchargements, fichiers de livres, vidéos ou progressions des élèves.
- Les routes de cours sont désormais `/courses/{urlSlug}/learn` et `/courses/{urlSlug}/learn/{lesson}`.
- Les routes de paiement sont désormais `/checkout/success/{ref}` et `/checkout/failure`.
- Le seul slug d’article avec une casse non standard est normalisé en minuscules.
- Les anciennes URL sont redirigées de façon permanente par Next.js (statut 308). La query string des retours de paiement est conservée.

L’inventaire complet des routes modifiées est dans [`url-migration-map-en-2026-10-22.csv`](url-migration-map-en-2026-10-22.csv). Le script [`generate-url-migration-map.py`](../scripts/generate-url-migration-map.py) le régénère depuis les catalogues.

## Alignements effectués

Les liens internes, les canoniques des fiches, les URL JSON-LD, le sitemap, la cartographie SEO et l’audit SEO utilisent les slugs publics anglais. Les pages de confirmation des livres et les liens de l’espace élève utilisent également ces slugs. Les endpoints `/api/…` et les identifiants de téléchargement restent inchangés : ce sont des interfaces techniques, pas des URL éditoriales.

Les nouveaux livres ajoutés depuis l’administration doivent recevoir un slug public anglais. Il est fixé après création afin d’éviter un changement d’URL sans redirection.

## Vérification

- `npm run typecheck` : réussi.
- `npm run build` : réussi.
- `npm run url:audit -- --url http://127.0.0.1:3000` : 202/202 anciennes routes répondent par une redirection permanente 308.
- `npm run seo:audit -- --url http://127.0.0.1:3000` : 212/212 routes publiques répondent en 200; sitemap à 201 URL; aucun lien interne mort, doublon de titre, problème de canonical ni ancienne fiche dans le sitemap.

## À propos du « hash »

Dans une URL, le hash désigne généralement le fragment après `#` (par exemple `#catalogue`), qui mène à une ancre dans la page. Ces fragments ne sont pas des chemins de page et ne sont pas modifiés dans cette migration.
