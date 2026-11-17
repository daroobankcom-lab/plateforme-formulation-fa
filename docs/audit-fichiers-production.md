# Audit des fichiers pour la production — Zibology (novembre 2026)

> Méthode : examen du **contenu** de chaque dossier (lecture du code, recherche
> des références croisées `grep`), jamais uniquement du nom. Objectif : liste
> précise de ce qui doit être transféré sur le serveur dédié, sans aucune
> régression fonctionnelle.

## Légende

- **A — Indispensable au fonctionnement** (lus à l'exécution par le site)
- **B — Nécessaire à la compilation / installation / déploiement**
- **C — Utile au développement, inutile en production**
- **D — Inutile au déploiement, excluable**

## Classification détaillée

### Racine

| Élément | Rôle vérifié | Catégorie |
|---|---|---|
| `app/` | Tout le site : 25+ routes pages, 17 routes API, 2 server actions, layout/métadonnées. Lu à l'exécution | **A** |
| `components/` | 20+ composants React (Header, Footer, BookCover, modales…) | **A** |
| `lib/` | 25 modules : auth (HMAC/scrypt), store JSON, panier, commandes, OTP, SMS, rate-limit, SEO, vidéos… | **A** |
| `data/*.json` | Catalogues lus au runtime ET au build (les ~130 redirections SEO de `next.config.ts` sont générées depuis `books.json`/`courses.json`) | **A** |
| `content/books/` (109 Mo) | PDF des livres vendus — servis par `/api/books/download` | **A** |
| `content/gratuit/` (27 Mo) | 51 dossiers pédagogiques — servis par `/api/free/download` après OTP | **A** |
| `content/livres/` (92 Mo) | ⚠️ **pas que du développement** : `app/api/covers/[slug]` sert les couvertures depuis `content/livres/<slug>/images/couverture` et `app/books/[slug]` lit les 3 premiers chapitres `.md` pour l'aperçu. Sources des PDF aussi, mais **requis au runtime** | **A** |
| `content/manuscrits/` (48 Ko) | Manuscrits sources des livres ; non lus par l'app, conservés (poids négligeable, valeur de source) | C |
| `public/images/` (20 Mo) | Statiques servies (photos formations, blog, marque, OG) | **A** |
| `public/icon*`, `favicon*`, `apple-touch-icon` | Favicons référencés par `app/layout.tsx` | **A** |
| `public/videos/logo-sting/` (5,2 Mo) | Animation de marque — **aucune page ne la référence** (vérifié par grep) ; conservée au dépôt comme actif de marque, exclue de la version serveur | C |
| `Dockerfile` | Build de l'image de production (multi-stage, non-root) | **B** |
| `docker/entrypoint.sh` | Amorçage des volumes au premier démarrage (copié dans l'image) | **B** |
| `docker-compose.yml` | Environnement de développement local | **B** |
| `deploy/` | Compose staging/production + modèle d'env (ajoutés ce jour) | **B** |
| `.github/workflows/` | CI (typecheck + 41 tests + build), génération PDF, déploiements | **B** |
| `.dockerignore`, `.gitignore`, `.gitattributes` | Configuration build/git | **B** |
| `.env.example` | Modèle des variables (aucun secret réel — vérifié) | **B** |
| `package.json` + `package-lock.json` | Dépendances (4 runtime) — requis au build | **B** |
| `next.config.ts`, `tsconfig.json` | Configuration Next/TS — requise au build | **B** |
| `scripts/` (836 Ko) | 32 scripts : tests, génération PDF, hachage mot de passe admin, export serveur… Inutiles à l'exécution mais opérationnels sur le serveur (régénération PDF, `hash:admin`) — **conservés** dans la version serveur vu leur poids dérisoire | C (conservé) |
| `README.md` | Mode d'emploi local/serveur | C (conservé) |
| `AGENTS.md` | Instructions pour agents IA de développement | C (exclu serveur) |
| `docs/` (11 Mo) | 6 PDF de présentation du rebranding + guides/audits techniques. Les guides de déploiement restent au dépôt ; rien n'est lu par l'app | C (exclu serveur) |
| `skills/` (48 Mo) | 21 jeux de compétences pour agents IA (design, SEO, science…) — aucun import, aucune référence du code | C (exclu serveur) |
| `livraisons-scripts-docx/` (126 Mo) | Livrables de formation DOCX/PPTX/XSD (441 docx, 148 pptx) — sources éditoriales, aucune référence du code | C (exclu serveur) |
| `tools/` (1,4 Mo) | Scripts Python de génération de figures de livres | C (exclu serveur) |
| ~~`docker/patch-blog-113.tar.gz` (22 Mo)~~ | **Artefact de build `.next` d'un ancien patch** — zéro référence dans tout le dépôt (vérifié). **Supprimé du dépôt** (récupérable dans l'historique git) | **D** |

### Points vérifiés expressément (pièges évités)

1. **`content/livres`** aurait pu être classé « sources de dev » — la lecture du code prouve le contraire (couvertures + aperçus au runtime). Conservé en entier.
2. **`data/*.json`** servent deux fois : runtime (catalogues) **et** build (redirections SEO) — tout garder.
3. **`scripts/`** contient `hasher-mot-de-passe-admin.mjs` (générer le hash scrypt du `.env` prod) et les générateurs PDF — utiles sur le serveur, coût nul.
4. **`public/videos`** : grep complet app/components/lib → zéro référence. Exclusion sûre.
5. `docker/patch-blog-113.tar.gz` : grep complet (ts/tsx/mjs/yml/ps1/md) → zéro référence. Suppression sûre.

## Bilan chiffré

| | Dépôt complet | Version serveur |
|---|---|---|
| Taille (hors .git) | ~463 Mo | **~259 Mo** |
| Contexte de build Docker | 463 Mo | ~259 Mo (`.dockerignore` durci) |
| Fonctionnalité | — | **identique, zéro régression** (même code, mêmes données servies) |

## Listes finales

### À conserver pour le serveur (A + B + C conservé)

```
app/  components/  lib/  data/  content/  public/ (sans videos/)
Dockerfile  docker/entrypoint.sh  docker-compose.yml  deploy/
scripts/  .github/  .env.example  .dockerignore  .gitignore  .gitattributes
package.json  package-lock.json  next.config.ts  tsconfig.json  README.md
```

### À exclure de la version serveur (justifié)

```
skills/                    48 Mo — agents IA (aucune référence code)
livraisons-scripts-docx/  126 Mo — livrables DOCX/PPTX (aucune référence)
tools/                    1,4 Mo — génération figures livres
docs/                     11 Mo  — documentation interne (guides restent au dépôt)
public/videos/            5,2 Mo — animation non référencée
AGENTS.md                        — instructions agents IA
docker/patch-blog-113.tar.gz     — SUPPRIMÉ du dépôt (artefact obsolète)
```

## Comment produire la version serveur

```powershell
# Windows (PowerShell) — après avoir commité vos changements
.\scripts\preparer-version-serveur.ps1
```

```bash
# Linux / CI
bash scripts/preparer-version-serveur.sh
```

Les deux scripts réalisent un `git archive` de HEAD avec les exclusions
ci-dessus → `dist/zibology-serveur-<date>.tar.gz`, décompressable puis
déployable par `docker compose -f deploy/docker-compose.production.yml up -d --build`.

## Accès administrateur (modifications du jour)

- Le lien « ورود مدیران » est **supprimé du footer** (toutes tailles d'écran : le footer utilise la même liste de liens en desktop/tablette/mobile).
- La connexion administrateur vit désormais à une **URL aléatoire non devinable** : constante `CHEMIN_CONNEXION_ADMIN` dans `lib/auth.ts` (dossier de route du même nom). Documentation : README.
- `/admin/login` n'existe plus (404). Sans session valide, `/admin` et toutes les pages enfants renvoient **404** au lieu de rediriger — l'URL de connexion n'est révélée à personne.
- Après déconnexion → page d'accueil.
- **Inchangés** : authentification HMAC + scrypt, révocation de jetons, rate-limit admin (5 essais/10 min puis blocage 30 min, double clé IP + compte), cookie httpOnly, `robots: noindex` sur les pages admin.
