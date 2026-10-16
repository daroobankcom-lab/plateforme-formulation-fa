# Analyse complète du dépôt — 16 octobre 2026

> Audit réalisé sur une copie complète du dépôt GitHub `daroobankcom-lab/plateforme-formulation-fa`
> (branche `main` = `553b77e`, plus toutes les branches distantes). Tous les chiffres ci-dessous
> ont été **recalculés** sur les fichiers, pas recopiés des documents du dépôt.

---

## 1. Réponse courte à vos deux questions

### « Est-ce que j'ai les 50 livres sur mon PC pour le Docker de mon site ? »

**Oui, les 50 livres y sont — mais le site ne les montre pas encore.**

| Vérification | Résultat |
|---|---|
| Les 50 volumes sont-ils dans Git ? | ✅ **50 / 50**, dans `content/livres/<slug>/` |
| Sont-ils dans l'image Docker ? | ✅ oui : `content/` est copié dans l'image (`/app/content-seed`) **et** monté depuis votre PC (`./content:/app/content`) |
| Sont-ils visibles / vendus / lisibles sur le site ? | ❌ **non** : aucune page, aucune entrée de catalogue |
| Ont-ils un PDF vendable ? | ❌ non : `content/books/` ne contient que **3 PDF de démonstration de ~1,5 Ko** (2 pages, texte latin) |

Autrement dit : **les fichiers sont livrés avec le site, mais le site ne les expose pas.** Un visiteur
de `http://localhost:3000/books` voit **3 livres** (des démos), pas les 50 volumes.

### « Verse les derniers changements sur mon PC local »

Je ne peux pas écrire directement sur votre PC (je n'ai accès qu'au dépôt GitHub). En revanche :
**tout est déjà publié sur GitHub, rien n'est en attente.** La branche `main` distante est au même
commit que ma copie de travail, et l'arbre de travail est propre (`nothing to commit`).

La seule action à faire sur votre PC est donc une **mise à jour Git** (§ 8) — rien à « pousser » de mon côté.

---

## 2. Le dépôt en un coup d'œil

```
plateforme-formulation-fa/          ~300 Mo au total (dont 118 Mo d'historique Git)
├── app/            (276 Ko)  29 pages Next.js 16 (App Router) + 7 routes API
├── components/     (48 Ko)   Header, Footer, BookCover, CourseCatalog, BlogCatalog, Icon, Acheter
├── lib/            (52 Ko)   auth (scrypt+HMAC), catalog, purchase, files, store, users, distribution
├── data/           (4,6 Mo)  catalogues JSON : 113 articles, 31 cours, 3 livres, 8 FAQ
├── content/
│   ├── livres/     (89 Mo)   ⭐ LA COLLECTION : 50 volumes persans + 2 livres FR/FA
│   ├── books/      (12 Ko)   3 « PDF » de démo (1,5 Ko chacun)
│   └── manuscrits/ (48 Ko)   plan des 50 sujets, prompt maître, carte anti-doublon
├── public/         (22 Mo)   images du blog (diagrammes SVG + photos de labo), couvertures
├── docker/         entrypoint.sh + patch-blog-113.tar.gz (4,5 Mo)
├── skills/         (48 Mo)   20 skills UI/UX, SEO, marketing, rédaction scientifique (docs pour agents IA)
├── scripts/        génération PDF démo, 100 blogs, index de collection, pagination
├── tools/livres/   générateurs et audits des figures SVG des volumes
├── Dockerfile + docker-compose.yml   image standalone Node 22, 1 service
└── docs/           distribution OmniRoute, refonte UI/UX, audit, catalogue blogs
```

Stack : **Next.js 16.4 + React 19 + TypeScript**, CSS maison (`app/globals.css`), **pas de base de
données** (JSON dans `data/`), auth maison (scrypt + cookie HMAC), paiement en **mode démo**
(`lib/purchase.ts` confirme l'achat sans passerelle bancaire).

---

## 3. La collection des 50 livres — état vérifié le 16/10/2026

Mesures refaites avec le barème officiel du dépôt (`scripts/compte-pages-mots.py` : 310 mots/page,
+0,25 page/tableau, +0,35 page/illustration) :

| Mesure | Valeur vérifiée | Valeur annoncée par `INDEX-COLLECTION.md` |
|---|---|---|
| Volumes du plan (numérotés 1 → 50) | **50** | 50 |
| Chapitres Markdown | **969** | — |
| Mots | **1 272 607** | 1 272 607 |
| Tableaux | **6 657** | 6 657 |
| Illustrations référencées | **1 150** | 1 150 |
| Pagination estimée | **≈ 6 172 pages** | ≈ 6 175 |
| `meta.json` présents | **50 / 50** | — |
| `livre.html` présents | **50 / 50** | — |
| Chapitres non vides | **50 / 50** | — |
| Images déclarées mais **absentes du disque** | **0** | — |
| Couvertures déclarées mais absentes | **0** | — |

Sur le disque : **851 SVG + 368 JPG** (illustrations génériques, schémas, photos de laboratoire,
couvertures), **2 460 fichiers** dans `content/livres/`, **89 Mo**.

Contenu de chaque volume : `meta.json` (titre, auteur, statut, `protection.filigrane = true`),
`00-plan.md` (structure + table anti-répétition), `NOTES.md`, `chapitres/` (17 à 20 fichiers `.md` en
persan RTL), `images/` (SVG + photos + couverture), `livre.html` (version relue, 200–370 Ko, A4,
table des matières cliquable), parfois `exports/`.

Découpage thématique : soins de la peau (1–20), cheveux (21–28), maquillage (29–35), plantes et
naturel (36–41), science de la formulation (42–47), réglementation et business (48–50).

Deux dossiers supplémentaires, hors des 50 du plan :
- `content/livres/formulation-cosmetique/` — guide général FR (31 chapitres, 26 189 mots)
- `content/livres/formulation-cosmetique-fa/` — traduction FA (32 chapitres, 23 162 mots)

> **Point de vigilance** : `livre.html` est une version **de relecture, non protégée** (le filigrane
> nominatif annoncé dans `meta.json` n'est pas encore implémenté — c'est écrit noir sur blanc en tête
> de `scripts/build-livre.py`). À ne pas publier tel quel si les volumes doivent être vendus.

---

## 4. Ce que le site affiche réellement aujourd'hui

| Type de contenu | En catalogue | Publié | Où c'est lu par le code |
|---|---|---|---|
| Articles de blog | 113 | 113 | `data/articles.json` → `app/blog/` |
| Cours | 31 | 31 | `data/courses.json` → `app/courses/` |
| Livres de la boutique | **3** | 3 | `data/books.json` → `app/books/` |
| **La collection des 50 volumes** | **0** | 0 | **aucune référence dans le code** |
| FAQ | 8 | 0 | `data/faq.json` |

Résultat d'une recherche exhaustive : `grep "content/livres"` dans `app/`, `lib/`, `components/` →
**aucun résultat**, ni sur `main`, ni sur votre branche locale. Le dossier n'est lu que par des
scripts hors application (`tools/livres/make-preview.py`, `scripts/build-livre.py`,
`scripts/index-collection.py`).

Fabriquer la prévisualisation HTML se fait donc **à la main**, en dehors du site :

```bash
python3 tools/livres/make-preview.py     # écrit /home/user/book-preview/… (hors du projet)
# puis : http://<hôte>:8000/<slug>/
```

Les 3 livres de la boutique, eux, pointent vers `content/books/<slug>/<fichier>.pdf` et sont
**protégés** : la page de téléchargement (`app/api/books/download/[slug]/route.ts` → `lib/files.ts`)
vérifie l'achat avant de servir le fichier, et les fichiers ne sont jamais dans `public/`.
C'est le bon modèle — mais il n'y a aujourd'hui aucun PDF réel derrière.

---

## 5. Docker : ce qui arrive vraiment dans le conteneur

`Dockerfile` (3 étapes : `deps` → `build` → `run`) :

| Étape | Ce qui se passe |
|---|---|
| `build` | `COPY . .` = **tout le projet sauf `.dockerignore`** → les 89 Mo de `content/livres/` **entrent dans l'image** |
| `run` | copie `.next/standalone`, `public/`, puis `data/` → `/app/data-seed` et `content/` → `/app/content-seed` |
| `entrypoint.sh` | 1er démarrage : si `/app/data/books.json` manque → copie `data-seed` → `/app/data` ; si `/app/content/books` est vide → copie `content-seed` → `/app/content` ; puis `node server.js` |

`docker-compose.yml` (1 seul service, `formulation-fa`, port 3000, `restart: unless-stopped`) monte
deux volumes depuis votre PC :

```yaml
- ./data:/app/data        # comptes, achats, messages, catalogue modifié par l'admin
- ./content:/app/content  # ⭐ FICHIERS DES LIVRES = les 50 volumes vivent ici
```

**Conséquence à retenir :** `./content` **écrase** `/app/content-seed`. Les 50 volumes que le site
pourrait servir sont donc lus chez vous, dans `C:\dev\plateforme-formulation-fa\content\livres\`.
Si ce dossier est vide ou partiel sur votre PC, l'application ne verra rien — même si l'image
contient les fichiers. Sinon `.dockerignore` exclut `skills/`, `node_modules`, `.next`, `.git`,
`.env` et les JSON de données personnelles : rien de gênant.

Note : sur `main`, `.dockerignore` exclut `skills/` (48 Mo de docs pour agents IA, inutiles au
runtime) ; sur votre branche locale cet ajout n'existe pas encore — le build y embarque donc 48 Mo
en plus, sans effet sur le site.

---

## 6. Git : deux lignes divergentes (à savoir avant de tirer)

```
b46f6c1  Redesign Persian site with editorial RTL design system   ← ancêtre commun
│
├── main (GitHub) — 553b77e  ─── 454 commits de travail : les 50 livres, 113 blogs + images,
│   │                            skills UI/UX/SEO, design éditorial (app/globals.css = 39 019 o)
│   └── d'où : content/livres = 89 Mo, app/globals.css = 39 Ko, + skills/ (48 Mo)
│
└── arena/6f66f6ec (votre PC) — f25b28f  ─── 2 commits seulement :
    d13fa5c « Sauvegarde refonte UI locale (site persan en production) »
    f25b28f « Ajout des 50 livres de la collection persane (depuis main) »
    → app/globals.css = 7 416 o (version ancienne), + app/sitemap.ts, app/robots.ts,
      lib/seo.ts, components/JsonLd.tsx, scripts/seo-audit.mjs, pages retravaillées
```

Points importants :

1. **`content/livres` est identique** sur les deux lignes (même arbre Git) → votre PC a bien les 50 volumes.
2. Votre branche locale (`arena/6f66f6ec-plateforme-formulation-fa`) est **poussée sur GitHub mais
   jamais fusionnée** dans `main`.
3. Les deux lignes ont **coexisté** : votre PC porte votre propre refonte d'interface (CSS de 7,4 Ko
   + SEO : sitemap, robots, JSON-LD), GitHub `main` porte le **design éditorial RTL** de 39 Ko + les
   skills + les images de blog.
4. Test de fusion effectué (`git merge-tree` entre `main` et votre branche) : **seulement 3 conflits**,
   tous sur le blog — `app/blog/page.tsx`, `app/blog/[slug]/page.tsx`, `data/articles.json`.
   Tout le reste (dont les 50 volumes et le CSS) se fusionne proprement.
5. Le seul élément absent de votre PC que contient `main` est **`skills/`** (48 Mo de documentation
   pour agents IA) — inutile au fonctionnement du site, et de toute façon exclu de l'image Docker.

---

## 7. Les 3 écarts à combler pour avoir « le site complet »

| # | Écart | Effet aujourd'hui | Ce qu'il faut faire |
|---|---|---|---|
| 1 | **Aucun lien entre `content/livres/` et le site** | Un visiteur ne voit rien des 50 volumes | Ajouter une route de lecture (ex. `/library` + `/library/[slug]`) qui lit `content/livres/<slug>/meta.json` et sert le `livre.html` (avec réécriture des chemins `images/`) |
| 2 | **`data/books.json` ne contient que 3 livres** | La boutique n'a que 3 titres (démo) | Soit générer 50 fiches livre (prix + PDF), soit publier les volumes en lecture libre — décision commerciale |
| 3 | **Aucun PDF réel** | Les 3 PDF de `content/books/` font 1,5 Ko ; les 50 volumes n'ont pas de PDF | Générer les PDF (mise en page persane RTL, filigrane nominatif) avant toute vente |

Le dépôt documente lui-même ce garde-fou (`content/manuscrits/README.md`) :
« La publication (page de lecture, prix, téléchargement) n'est pas automatique. Elle demande une
validation explicite. »

---

## 8. Mettre à jour votre PC (Windows / PowerShell)

```powershell
cd C:\dev\plateforme-formulation-fa

# 1. Voir où vous en êtes
git status
git branch --show-current
git log --oneline -3

# 2. Sauvegarder votre travail local (déjà poussé, mais on sécurise)
git add -A
git commit -m "Sauvegarde locale avant mise a jour"   # seulement s'il y a des modifs

# 3. Récupérer tout ce qui est sur GitHub
git fetch origin --prune

# 4. Option A — passer sur la version "usine" (design éditorial + 50 livres + skills)
git checkout main
git pull origin main

# 5. Option B — garder votre interface locale et y intégrer main (3 conflits à régler)
git checkout arena/6f66f6ec-plateforme-formulation-fa
git merge origin/main

# 6. Vérifier que les 50 livres sont bien sur le disque
(Get-ChildItem .\content\livres -Directory).Count     # doit afficher 52

# 7. Reconstruire et relancer le site
docker compose up -d --build
start http://localhost:3000
```

Contrôles utiles après démarrage :

```powershell
docker compose exec web ls /app/content/livres | Measure-Object -Line   # 52 lignes attendues
docker compose exec web ls /app/data/livres* 2>$null                    # (n'existe pas : normal)
docker compose logs --tail=50 web
```

> ⚠️ `docker compose up -d --build` **reconstruit l'image** ; compte ~3 à 6 minutes la première fois
> (installation npm + `next build`). Le volume `./data` **conserve** les comptes et les achats déjà
> enregistrés ; `entrypoint.sh` ne recopie les données de démo que si le volume est vide.

---

## 9. Ce qui reste à décider (côté produit, pas technique)

1. **Les 50 volumes : gratuits en lecture en ligne, ou payants ?** Le `meta.json` de chaque volume
   déclare `protection.accesProtege = true` — ce qui suggère une intention de vente, mais aucun
   mécanisme n'est branché.
2. **Quelle interface garder en production ?** Votre refonte locale (branche `arena/6f66f6ec`) ou le
   design éditorial de `main` — ou la fusion des deux (3 conflits seulement sur le blog).
3. **Faut-il générer les PDF persans ?** Nécessite une chaîne de mise en page RTL (la police
   Vazirmatn est déjà embarquée via `@fontsource/vazirmatn`) et le filigrane nominatif promis.

---

*Rapport généré le 16 octobre 2026 à partir de l'état réel du dépôt : `main` = `553b77e`,
branche locale = `f25b28f`. Aucune donnée n'a été modifiée dans `content/` ni `data/`.*
