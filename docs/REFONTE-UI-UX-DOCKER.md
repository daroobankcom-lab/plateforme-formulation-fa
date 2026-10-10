# Refonte UI/UX du site persan — analyse et installation Docker

## Périmètre audité

La structure `app/`, `components/`, `lib/`, les catalogues JSON, le thème CSS, les assets et la configuration Docker ont été examinés avant la refonte. Le site utilise Next.js 16, React 19, des Server Actions, des catalogues JSON montés dans Docker, des sessions signées et des téléchargements protégés.

| Parcours | Routes conservées | Constats avant refonte | Changement apporté |
|---|---|---|---|
| Découverte | `/`, `/about`, `/faq`, `/contact` | Hero sombre peu hiérarchisé, cartes répétitives, contact sans confirmation visible | Accueil éditorial avec photo existante, parcours pédagogiques différenciés, accordéons unifiés, confirmation de l'envoi du formulaire |
| Formation | `/courses`, `/courses/[slug]`, `/in-person`, `/distance-learning` | Filtres et styles par page incohérents, cartes presque identiques, CSS local difficile à maintenir | Cartes cours illustrées, filtres lisibles, système de sections et de CTA cohérent, mises en page adaptatives |
| Commerce / lecture | `/books`, `/books/[slug]`, `/books/confirmation/[slug]`, `/blog`, `/blog/[slug]` | Vignettes et métadonnées peu différenciées, emoji sur les articles | Traitement « bibliothèque » des livres, cartes éditoriales pour les articles, page de lecture aérée ; achat et téléchargement inchangés |
| Comptes | `/login`, `/register`, `/account` | Formulaires semblables mais sans système commun ; états de compte peu mis en avant | Formulaires communs, focus visible, en-tête de compte contrasté, états de chargement conservés |
| Administration | `/admin/login`, `/admin`, `/admin/books`, `/admin/orders`, `/admin/distribution` | Sidebar rigide, grilles de formulaires non adaptées aux petits écrans, tables débordantes | Navigation admin mobile, panneaux unifiés, formulaires adaptatifs, défilement horizontal des tableaux |
| Documents | `/terms`, `/privacy` | Long texte dans le même fond que le reste du site | Surfaces de lecture plus confortables sans changer le texte |

Les routes `app/api/`, la logique de prix serveur (`lib/purchase.ts`), l'authentification (`lib/auth.ts`), les actions d'administration, la protection des fichiers et les données utilisateurs ne sont **pas** modifiées par la refonte. Aucune page n'est supprimée. Les catalogues et les fichiers privés ne sont pas remplacés.

## Direction de design et sources

- **Taste Skill** (`skills/taste-skill/SKILL.md`) : lecture du brief, refonte plutôt qu'ajout de couches décoratives. Direction « laboratoire botanique / publication scientifique accessible » : photographie existante, espaces de respiration, parcours identifiables. La police persane Vazirmatn et la charte de la marque restent en place.
- **UI/UX Pro Max** (`skills/pro-max-ui-ux-pro-max/`) : hiérarchie, recherche et filtres, navigation Next.js, contraste et interactions. Sa suggestion automatique « Liquid Glass » a été écartée : peu pertinente pour un site de formation et plus coûteuse en lisibilité/performance.
- **Jakub Krehel / better-*** : revues de structure, lisibilité, formulaires, focus et responsive.
- **Design Motion Principles** : animations courtes uniquement pour les interactions utiles (survol/pression), avec `prefers-reduced-motion`. Aucun scroll-jacking, aucune animation indispensable pour comprendre le contenu.

Système : fond ivoire, vert pin foncé pour les actions, laiton pour les détails, cartes à faible profondeur, typographie Vazirmatn. CSS RTL avec propriétés logiques ; les couleurs et comportements partagés résident dans `app/globals.css`. Les styles locaux de formation ont été supprimés pour éviter plusieurs thèmes concurrents.

## Contrôles effectués

- `npx tsc --noEmit` : OK.
- `npm run build` : OK, 43 pages Next.js générées, routes dynamiques conservées.
- Vérification HTTP des 23 chemins représentatifs (toutes les pages publiques, fiches cours/livres/articles, accès admin, confirmation protégée) : réponses 200 ou redirections attendues vers login / fiche livre ; document `lang="fa" dir="rtl"`.
- `git diff --check` : OK.
- Les interactions réelles d'achat, de téléchargement, d'administration et l'affichage sur votre navigateur doivent encore être validés **dans votre environnement**, avec vos données et votre configuration `.env`. Le mode paiement du projet reste un mode démonstration.
- Docker n'est pas installé dans cet environnement de travail : le `Dockerfile` et `docker-compose.yml` ont été relus et conservés, mais `docker compose up --build` doit être testé sur votre ordinateur.

## Récupérer le code sur votre ordinateur portable (PowerShell)

Cette refonte est publiée sur la branche **`arena/6f66f6ec-plateforme-formulation-fa`** du dépôt GitHub. Le code est directement dans les fichiers du site (pas de ZIP séparé à recopier). Depuis votre clone existant :

```powershell
cd C:\dev\plateforme-formulation-fa
# Vérifiez d'abord si vous avez des changements non enregistrés et sauvegardez-les.
git status
git fetch origin arena/6f66f6ec-plateforme-formulation-fa
git switch --track origin/arena/6f66f6ec-plateforme-formulation-fa
# Si cette branche existe déjà localement, utilisez plutôt :
# git switch arena/6f66f6ec-plateforme-formulation-fa
# git pull --ff-only origin arena/6f66f6ec-plateforme-formulation-fa
```

Ne remplacez pas votre fichier `.env` ni vos données. Pour une **première installation uniquement**, créez `.env` depuis `.env.example` et remplacez `AUTH_SECRET` (au moins 32 caractères aléatoires) et `ADMIN_PASSWORD` par vos valeurs privées. N'ajoutez jamais `.env` à Git.

```powershell
# Réutilise les volumes ./data et ./content existants : commandes sans suppression.
docker compose up -d --build
docker compose ps
start http://localhost:3000
```

Si le port 3000 est occupé, arrêtez le conteneur qui l'utilise ou ajustez le mapping `ports` dans votre copie de `docker-compose.yml`. Pour vérifier les logs : `docker compose logs -f web`. Les volumes `./data` et `./content` conservent comptes, achats et livres lorsque l'image est reconstruite. **N'utilisez pas** `docker compose down -v` pour cette mise à jour : cela effacerait les volumes Docker nommés si vous en ajoutez ultérieurement.

Pour une nouvelle copie du projet : `git clone --branch arena/6f66f6ec-plateforme-formulation-fa https://github.com/daroobankcom-lab/plateforme-formulation-fa.git`, puis `cd plateforme-formulation-fa`, configurez `.env` et exécutez `docker compose up -d --build`.
