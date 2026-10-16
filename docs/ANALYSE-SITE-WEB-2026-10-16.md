# 🔬 Analyse complète du site web — کاسمتیک‌پرو (CosmetiquePro)

**Date :** 16 octobre 2026
**Dépôt :** `daroobankcom-lab/plateforme-formulation-fa`
**Branche analysée :** `main` (commit `63dc73f6`)
**Build :** ✅ Next.js 16.4.0 — 43 pages compilées avec succès (Turbopack, 5.6 s)

---

## 1. Vue d'ensemble

| Aspect | Détail |
|---|---|
| **Produit** | Plateforme éducative en **persan (فارسی)** pour la formulation cosmétique et dermatologique |
| **Nom de marque** | کاسمتیک‌پرو (CosmetiquePro) — آکادمی فرمولاسیون |
| **Stack technique** | **Next.js 16** + **React 19** + TypeScript 5, CSS natif (pas de framework CSS) |
| **Police** | Vazirmatn (400/500/700/800) — police persane via `@fontsource` |
| **Architecture** | Fichier-mémoire (JSON dans `data/`), sans BDD externe |
| **Déploiement** | Docker (Alpine + Node 22), mode standalone Next.js |
| **Langue** | 100 % RTL persan — `lang="fa" dir="rtl"` |
| **Public cible** | Formulateurs cosmétiques iranophones (professionnels et amateurs) |

---

## 2. Architecture du site

### 2.1 Pages (30 routes, 43 fichiers générés)

| Route | Type | Description |
|---|---|---|
| `/` | Dynamique | Page d'accueil — hero, avantages, parcours d'apprentissage, cours/livres sélectionnés, méthode, témoignage, FAQ, CTA |
| `/courses` | Dynamique | Catalogue des cours vidéo avec filtres (recherche, pôle, niveau) |
| `/courses/[slug]` | Dynamique | Fiche détail d'un cours (programme, matières, prix, achat) |
| `/books` | Dynamique | Boutique de livres numériques (3 livres PDF) |
| `/books/[slug]` | Dynamique | Fiche détail d'un livre |
| `/blog` + `/blog/[slug]` | Dynamique | Magazine éducatif (articles structurés en blocs) |
| `/in-person` | Statique | Page formation présentielle (ateliers) |
| `/distance-learning` | Statique | Page formation à distance (classes en direct) |
| `/about` | Statique | À propos de l'académie |
| `/contact` | Dynamique | Formulaire de contact (avec actions serveur) |
| `/faq` | Dynamique | FAQ (8 questions) |
| `/login`, `/register` | Statique | Authentification utilisateur |
| `/account` | Dynamique | Espace personnel + bibliothèque |
| `/terms`, `/privacy` | Statique | Mentions légales |
| `/admin/*` | Dynamique | Panneau admin (cours, livres, commandes, distribution) |

### 2.2 APIs (7 routes)

| Endpoint | Fonction |
|---|---|
| `POST /api/auth/login` | Connexion (email + mot de passe) |
| `POST /api/auth/register` | Inscription |
| `POST /api/auth/logout` | Déconnexion |
| `GET /api/auth/me` | État de session |
| `POST /api/purchase` | Achat cours/livre (mode démo) |
| `GET /api/account` | Profil + achats |
| `GET /api/books/download/[slug]` | Téléchargement protégé de livre |

### 2.3 Structure des données

| Fichier | Contenu | Volume |
|---|---|---|
| `data/courses.json` | Catalogue des cours | **32 cours** publiés, 6 pôles thématiques |
| `data/books.json` | Livres numériques | **3 livres** PDF (124–212 pages) |
| `data/articles.json` | Articles de blog | Variable |
| `data/faq.json` | FAQ | 8 questions/réponses |
| `data/users.json` | Utilisateurs enregistrés | Git-ignoré (données privées) |

---

## 3. Catalogue de cours — Analyse

### 3.1 Organisation en 6 pôles

| Pôle | Cours | Niveaux | Gamme de prix (Toman) |
|---|---|---|---|
| **1** — Pré-formulation et matières premières | 7 | Débutant → Avancé | 2 100 000 – 3 400 000 |
| **2** — Galénique émulsions et mousses | 4 | Tous → Avancé | 2 400 000 – 4 900 000 |
| **3** — Dermocosmétique et actifs cliniques | 12 | Débutant → Avancé | 1 800 000 – 4 500 000 |
| **4** — Sciences capillaires et conditionneurs | 4 | Tous → Avancé | 2 200 000 – 3 000 000 |
| **5** — Chimie et art de la savonnerie | 4 | Tous → Moyen | 2 100 000 – 2 400 000 |
| **6** — Évaluation cutanée et clinique | 1 | Avancé | 3 600 000 |

**Total : 32 cours**, de 6 à 16 heures, prix de 1 800 000 à 4 900 000 Toman.

### 3.2 Observations sur le contenu

- ✅ **Nomenclature INCI** utilisée correctement dans les matières premières
- ✅ **Programme structuré** en 3–6 séances par cours
- ⚠️ **Descriptions répétitives** : le `resume` et la `description` de chaque cours suivent un template identique (« در این دوره، [sujet] را به‌صورت نظام‌مند و کاربردی می‌آموزید… »). Un contenu éditorial plus riche serait préférable.
- ⚠️ **Programmes génériques** : les 4 points du programme sont identiques pour presque tous les cours (mêmes libellés). Ils mériteraient d'être personnalisés par cours.

---

## 4. Analyse technique

### 4.1 ✅ Points forts

| Domaine | Évaluation |
|---|---|
| **Sécurité** | Mots de passe hashés `scrypt` + timing-safe compare, tokens HMAC signés avec expiration, cookies session signés, prix côté serveur, téléchargements protégés |
| **RTL / i18n** | Implémentation RTL exemplaire — `dir="rtl"`, police Vazirmatn, nombres persans (fa-IR), dates persanes, `localeCompare("fa")` |
| **Accessibilité** | Skip-link, `aria-expanded`/`aria-controls` sur le menu burger, `aria-pressed` sur les filtres, `aria-live="polite"` sur les résultats, `:focus-visible` global, `prefers-reduced-motion` |
| **Design system** | Tokens CSS sémantiques (pine, brass, cream), pas de dépendance externe, cohérence visuelle |
| **Performance** | Images `unoptimized` activé (acceptable en dev, à revoir en prod), `fetchPriority="high"` sur le hero |
| **Architecture** | Fichier-mémoire simple et portable, Docker-ready, séparation claire lib/components/app |
| **Build** | TypeScript strict, 0 erreurs, compilation rapide (5.6 s avec Turbopack) |

### 4.2 ⚠️ Points à améliorer

| # | Priorité | Problème | Recommandation |
|---|---|---|---|
| 1 | 🔴 **SEO** | `metadata` limitée à la page d'accueil. Pas de métadonnées Open Graph / Twitter Cards dynamiques pour les pages cours/livres/blog | Ajouter `generateMetadata()` par page dynamique avec `og:title`, `og:description`, `og:image` |
| 2 | 🔴 **Images** | `images: { unoptimized: true }` dans `next.config.ts` — Next.js ne redimensionne ni ne convertit les images. Le hero est un JPG non optimisé. | Activer `next/image` avec AVIF/WebP en production, supprimer `unoptimized` |
| 3 | 🟠 **Pas de SSG partiel** | Toutes les pages de cours/livres sont dynamiques (`force-dynamic` ou données lues au runtime). Les 32 cours + 3 livres pourraient être pré-rendus. | Utiliser `generateStaticParams()` pour les slugs connus, ISR avec revalidation |
| 4 | 🟠 **CSS monolithique** | Un seul fichier `globals.css` de 39 Ko (324 lignes). Maintenabilité difficile à mesure que le site grandit. | Découper en CSS Modules ou adopter un système (Tailwind, Vanilla Extract) |
| 5 | 🟠 **Pas de tests** | Aucun test unitaire, d'intégration ou E2E détecté | Ajouter Vitest + Playwright pour les flux critiques (achat, inscription) |
| 6 | 🟠 **Pas de sitemap/robots** | Pas de `sitemap.xml` ni `robots.txt` | Ajouter `app/sitemap.ts` et `app/robots.ts` |
| 7 | 🟡 **Admin par fichier** | Le mot de passe admin est en clair dans `.env` (`ADMIN_PASSWORD`), vérifié avec `timingSafeEqual` (bien) mais stocké non hashé | Hasher aussi le mot de passe admin avec scrypt |
| 8 | 🟡 **Pas de pagination** | Le catalogue de 32 cours charge tout d'un coup. Acceptable aujourd'hui mais problématique à 100+ cours. | Ajouter une pagination côté client ou serveur |
| 9 | 🟡 **Pas de recherche globale** | La recherche est limitée au catalogue de cours | Recherche unifiée cours + livres + articles |
| 10 | 🟡 **Paiement en mode démo** | Aucune passerelle de paiement connectée (ZarinPal, Stripe) | Documenter l'intégration ZarinPal pour le marché iranien |
| 11 | 🟡 **Pas d'internationalisation** | Site 100 % persan sans mécanisme i18n pour un futur multilingue | Préparer `next-intl` ou `i18next` si expansion prévue |
| 12 | ℹ️ **Dépendances minimales** | Seulement 3 dépendances (Next, React, React-DOM + Vazirmatn) — excellent pour la sécurité mais pourrait manquer d'outils (linting, formatting) | Ajouter ESLint, Prettier, husky |

### 4.3 Architecture sécurité — évaluation détaillée

```
┌─────────────────────────────────────────────────────────────────┐
│                    SÉCURITÉ — SCORE : 8/10                       │
├─────────────────────┬───────────────────────────────────────────┤
│ Hash mots de passe  │ ✅ scrypt + sel aléatoire + 64 octets    │
│ Tokens session      │ ✅ HMAC-SHA256 + expiration + base64url  │
│ Timing attacks      │ ✅ timingSafeEqual partout               │
│ Cookies             │ ✅ HttpOnly (implicite Next.js)          │
│ Prix                │ ✅ Validés côté serveur                  │
│ Fichiers livres     │ ✅ Hors de public/, download par API     │
│ CSRF                │ ⚠️  Pas de token CSRF explicite          │
│ Rate limiting       │ ❌ Absent sur /api/auth/login            │
│ Headers sécurité    │ ⚠️  Pas de CSP, X-Frame-Options, HSTS   │
│ Admin password      │ ⚠️  En clair dans .env                   │
└─────────────────────┴───────────────────────────────────────────┘
```

---

## 5. Design UI/UX — Évaluation

### 5.1 Design system

- **Palette** : Pin (vert sombre), laiton (doré), crème — identité « laboratoire éditorial » cohérente
- **Typographie** : Vazirmatn en 4 graisses, excellente lisibilité en persan
- **Composants** : Cards, badges, pills, buttons (primary/gold/ghost/light), FAQ accordéons, filtres
- **Icônes** : SVG inline via composant `<Icon>` (12 icônes Lucide-style) — pas d'emoji

### 5.2 Responsive

| Breakpoint | Comportement |
|---|---|
| **>1090px** | Grilles complètes (4 colonnes), navigation horizontale |
| **860–1090px** | 2 colonnes avantages, navigation compacte |
| **620–860px** | Menu burger, grilles 1–2 colonnes, hero empilé |
| **<620px** | Layout mobile complet, grilles 1 colonne |
| **<400px** | Adaptations fines (footer 2 colonnes, hero full-width) |

### 5.3 Audit UI/UX existant

Un audit complet est déjà documenté dans `docs/AUDIT-UI-UX-SITE-PERSAN.md` avec 10 corrections appliquées :
- Contraste WCAG des boutons dorés corrigé (3.78:1 → 6.60:1)
- Focus visible global ajouté
- Letter-spacing persan supprimé
- Support `prefers-reduced-motion`
- Tailles tactiles corrigées (min 44px)

---

## 6. Contenu éditorial

### 6.1 Forces

- ✅ **Texte 100 % persan natif** — pas une traduction automatique
- ✅ **Terminologie technique** correcte (INCI, HLB, TEWL, BPL, etc.)
- ✅ **Ton éditorial** professionnel et engageant
- ✅ **Structure narrative** de la page d'accueil : accroche → bénéfices → parcours → cours → méthode → livres → témoignage → FAQ → CTA

### 6.2 Faiblesses

- ⚠️ **Contenu programmatique** : descriptions de cours template-isées
- ⚠️ **1 seul témoignage** (مریم احمدی) — manque de preuve sociale
- ⚠️ **Pas de page instructeur** ou bio d'équipe visible
- ⚠️ **Blog** : articles.json existe mais pas de contenu visible dans le dépôt

---

## 7. Distribution et marketing

### 7.1 Multi-canal (OmniRoute)

Le site intègre une architecture de distribution vers **24 destinations** :
- Telegram, HubSpot (CMS Blog), WordPress, LinkedIn, Mastodon, Bluesky, DEV.to
- Webhooks Discord et Slack
- Configuré via variables d'environnement

### 7.2 Fonctionnalités marketing

- ✅ Ribbon promotionnel en haut de page
- ✅ CTA multiples (inscription gratuite, consultation)
- ✅ Modes d'apprentissage mis en avant (vidéo, présentiel, en ligne)
- ⚠️ Pas de newsletter / capture email
- ⚠️ Pas de réseau social visible dans le footer
- ⚠️ Pas de page de témoignages complète

---

## 8. Recommandations prioritaires

### 🔴 À faire maintenant (Sprint 1)

1. **SEO** — Ajouter `generateMetadata()` avec Open Graph sur toutes les pages dynamiques
2. **Images** — Supprimer `unoptimized: true`, passer en `next/image` avec optimisation
3. **Sitemap + robots.txt** — `app/sitemap.ts` et `app/robots.ts`
4. **Headers sécurité** — Ajouter `Content-Security-Policy`, `X-Frame-Options`, `Strict-Transport-Security` dans `next.config.ts`

### 🟠 À faire bientôt (Sprint 2)

5. **SSG/ISR** — `generateStaticParams()` pour les cours et livres
6. **Rate limiting** — Sur les endpoints d'authentification
7. **Tests** — Ajouter un minimum de tests (Vitest + Playwright)
8. **Contenu** — Personnalisé les descriptions de cours et ajouter des témoignages

### 🟡 À planifier (Backlog)

9. **Paiement réel** — Intégration ZarinPal (marché iranien)
10. **CSS modulaire** — Découpage du CSS monolithique
11. **Pagination** — Catalogue paginé
12. **Newsletter** — Capture email + séquence

---

## 9. Résumé exécutif

**کاسمتیک‌پرو** est une plateforme éducative **techniquement solide** et **bien conçue** pour le marché iranophone de la formulation cosmétique. Le code est propre, le design system cohérent, et la sécurité bien pensée pour un projet sans base de données.

| Critère | Note | Commentaire |
|---|---|---|
| Code & architecture | ⭐⭐⭐⭐⭐ | Clean, TypeScript strict, Docker-ready |
| Sécurité | ⭐⭐⭐⭐ | Solide mais manque rate limiting + headers |
| Design & UX | ⭐⭐⭐⭐⭐ | Éditorial, accessible, RTL parfait |
| SEO | ⭐⭐ | Métadonnées manquantes, pas de sitemap |
| Performance | ⭐⭐⭐ | Build rapide mais images non optimisées |
| Contenu | ⭐⭐⭐ | Bon texte mais descriptions template-isées |
| Tests | ⭐ | Aucun test automatisé |
| **Moyenne** | **⭐⭐⭐½** | **Base solide, prête pour la production avec les corrections SEO/sécurité** |

---

*Analyse générée par Arena.ai — 16 octobre 2026*
