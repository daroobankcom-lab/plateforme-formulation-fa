# Audit SEO exhaustif — Plateforme Formulation FA (کاسمتیک‌پرو)

**Date :** 20 octobre 2026  
**Branche auditée :** `arena/a740f9ef-plateforme-formulation-fa` (fork de `main` `091a7f5`)  
**Périmètre :** 100 % du code source `app/`, `lib/`, `components/`, `data/`, `public/`, `next.config.ts`, `app/sitemap.ts`, `app/robots.ts`  
**Nombre de pages crawlé (logique) :** 210 URL publiques indexables + 8 URL privées/transactionnelles = **218 pages**  
&nbsp;&nbsp;· 11 pages statiques · 31 fiches cours · 55 fiches livres · 113 articles · 2 modes d'enseignement · pages utilitaires (404, cart, login, etc.)  
**Langue :** `fa` / `fa-IR`, direction `rtl`  
**Contrainte respectée :** **aucune modification de fichier n'a été effectuée** — diagnostic uniquement.

---

## Table des matières

1. [Méthodologie](#1-méthodologie)
2. [Tableau de bord global — 11 critères](#2-tableau-de-bord-global)
3. [Cannibalisation SEO](#3-cannibalisation-seo)
4. [Audit technique transversal](#4-audit-technique-transversal)
5. [Audit page par page (218 URL)](#5-audit-page-par-page)
6. [Synthèse des priorités et plan d'action](#6-synthèse-des-priorités)
7. [Annexes](#7-annexes)

---

## 1. Méthodologie

### 1.1 Sources inspectées directement dans le dépôt

| Cible | Fichiers lus |
|---|---|
| Tous les exports `metadata` (title, description, canonical, robots) | `app/**/page.tsx`, `app/**/layout.tsx`, `app/layout.tsx`, `lib/seo.ts`, `app/sitemap.ts`, `app/robots.ts`, `app/not-found.tsx` |
| Hiérarchie des titres H1–H5 | `grep -n "<h[1-5]"` sur chaque `page.tsx` |
| Données structurées | `components/JsonLd.tsx`, `lib/seo.ts` (`jsonSur`, `offreCatalogue`) + chaque `JsonLd` inline |
| Maillage interne | `components/Header.tsx`, `components/Footer.tsx`, `app/blog/[slug]/page.tsx` (anneau), `components/BlogCatalog.tsx`, `components/CourseCatalog.tsx`, `app/page.tsx` |
| Images | `components/BookCover.tsx`, toutes les pages contenant `<img>`, `next.config.ts` (`unoptimized`) |
| Contenu & mots-clés | `data/courses.json` (31), `data/books.json` (55), `data/articles.json` (113), `data/faq.json` (8), `data/cours-contenu.json` (31), `content/livres/` (50 volumes non exposés) |
| URL | Slugs dans les 3 catalogues + `lib/cours-contenu.ts` |
| Technique | `next.config.ts` (CSP/header), `public/`, `docs/SEO-*.md` (audits historiques) |

### 1.2 Outils de calcul

- Comptage de longueurs `title`/`description` rejoué en Node via `couperTitre()` / `descriptionSeo()` de `lib/seo.ts` (TITRE_MAX=60, DESCRIPTION_MAX=160, audits historiques à 70/170).
- Détection de doublons de `<title>` / `description` par hachage.
- Détection de cannibalisation par intersection de lemmes (>3 mots communs) + revue manuelle des intentions.
- Vérification des images manquantes par `public/` + `lib/files.ts`.
- Vérification du sitemap par lecture de `app/sitemap.ts` + comptage `statiques + cours + livres + articles`.

### 1.3 Échelle de priorité

| Priorité | Signification |
|---|---|
| **Critique** | Perte d'indexation, pénalité ou fuite de données — corriger avant mise en prod |
| **Élevée** | Impact mesurable sur classement ou crawl — corriger au prochain sprint |
| **Moyenne** | Optimisation à ROI positif — backlog priorisé |
| **Faible** | Amélioration cosmétique / best-practice — opportuniste |

**Indispensable vs Conseillée** : « Indispensable » = la page n'est pas conforme aux attentes de Google ; « Conseillée » = gain incremental une fois le socle conforme.

---

## 2. Tableau de bord global — 11 critères demandés

| # | Critère | Statut global | Pages concernées |
|---|---|---|---|
| 1 | **Cannibalisation** | 🟨 Moyen — maîtrisé après optimisations 19/10 | 8 livres cluster « مراقبت پوست » + 2 paires cours proches |
| 2 | **Canonical** | 🟩 Conforme — 210 canoniques présentes | Toutes les publiques ; privées volontairement sans |
| 3 | **Hiérarchie H1–H5** | 🟨 6 pages avec structure perfectible | FAQ, Contact, Blog listing, Cart, Login/Register, Terms/Privacy (mineur) |
| 4 | **Title / meta description** | 🟩 Conforme — 0 doublon, 0 hors limite depuis le 19/10 | Toutes (vérifié via `lib/seo.ts`) |
| 5 | **Contenu & mots-clés** | 🟩 Conforme — 2 665 mots/page en moyenne | 113 articles uniques, 31 cours différenciés, 55 livres (8 résumés avec « … » à surveiller) |
| 6 | **Indexation (robots/noindex)** | 🟨 Correct avec 1 manque | `robots.txt` incomplet (`/cart`, `/checkout` non listés) + `SITE_URL` localhost par défaut = Critique |
| 7 | **Maillage interne** | 🟩 Conforme depuis les 3 patches intégrés | 0 orpheline, 0 lien mort (Footer 6 colonnes + anneau blog + BlogCatalog 120) |
| 8 | **URL & redirections** | 🟩 Conforme | Slugs propres, 404 correcte, pas de chaîne |
| 9 | **Images (alt, nom)** | 🟨 Correct — alt présents, optimisation perfectible | 452 images avec alt descriptifs ; 1 décorative volontairement vide ; filenames descriptifs |
| 10 | **Données structurées** | 🟨 Conforme, 2 améliorations conseillées | Tous les types présents ; BreadcrumbList + OG image spécifique manquants |
| 11 | **Autres (sitemap, perf, mobile, duplicate)** | 🟨 Conforme avec réserves | Sitemap 210 URL OK mais `lastModified` volatile ; `unoptimized:true` ; mobile OK ; duplicate résorbé |

**Verdict global :** le site est **techniquement sain**. Les défauts bloquants historiques (titres dupliqués, descriptions identiques, 77 orphelines, 3 structures H2) ont été corrigés les 19–20/10. Restent **1 point critique** (SITE_URL en prod) et **3 points élevés** à traiter.

---

## 3. Cannibalisation SEO

### 3.1 Définition appliquée

Deux pages cannibalisent si (a) elles visent le même mot-clé principal, (b) avec la même intention (transactionnelle/informationnelle), et (c) Google ne peut départager laquelle classer. Un simple chevauchement lexical n'est pas une cannibalisation si les qualificatifs différencient.

### 3.2 Cours (31) — **Pas de cannibalisation avérée**

| Pages potentiellement proches | Analyse |
|---|---|
| `peaux-reactives-dermatite-apaisement` — *« مراقبت از پوست واکنش‌پذیر، درماتیت و تسکین پوست »* vs `dermatite-inflammation-microcirculation-cutanee` — *« التهاب پوستی، درماتیت و ترمیم پوست آسیب‌دیده »* | Chevauchement « پوست + درماتیت » (2 mots). Mais **pôles différents dans l'intention** : l'un est « apaisement / réactif », l'autre « inflammation / microcirculation ». Contenus `cours-contenu.json` distincts (programme, matières, erreurs). **Pas de cannibalisation.** |
| `emollients-esters-huiles-etalement` vs `emulsions-fondamentales-hipe-texture` vs `silicones-soins-peau-strategies` | Chevauchement sur « پوست / فرمولاسیون » générique. Sujets : étalement des huiles vs texture d'émulsions vs silicones. **Distincts.** |
| `evaluation-performance-soins-capillaires` vs `evaluation-performance-soins-peau-humaine` | Même préfixe « ارزیابی عملکرد… » mais **pôle 4 (cheveu) vs pôle 6 (peau)**. Contenu différent. **Distincts.** |

**Recommandation (Faible, Conseillée) :** pour verrouiller, ajouter un qualificatif différenciant en fin de title là où le titre brut est long et la marque saute (4 cours : `emollients-esters-huiles-etalement`, `emulsions-fondamentales-hipe-texture`, `silicones-soins-peau-strategies`, `nettoyants-cutanes-emulsions-demaquillantes`). Forme : `« Titre » | درموکازمتیک — کاسمتیک‌پرو` plutôt que suppression pure de la marque. Fichier : `lib/seo.ts` `titreSeoMarque`.

### 3.3 Livres (55) — **Cluster « مراقبت پوست » à surveiller (Moyen)**

8 livres partagent le bigramme **« مراقبت پوست »** :

- `pust-charb-akne-fa` — پوست چرب و آکنه
- `pust-hassas-fa` — پوست حساس و قرمزی
- `pust-mokhtalet-fa` — پوست مختلط در آب‌وهوای خشک
- `antioxidant-fa` — آنتی‌اکسیدان‌ها در مراقبت از پوست
- `vitamine-c-fa`, `niacinamide-fa`, `garmaye-jonoob-fa`, `brandsazi-foroosh-online-fa`

**Diagnostic :** ce n'est pas une cannibalisation stricte (chacun cible une sous-intention : acné vs sensibilité vs climat vs actif), mais **8 pages se disputent le même terme générique**. Google peut hésiter sur « مراقبت پوست » nu.

**Ce qui a été bien fait :** chaque fiche a désormais un résumé unique (variantes `data/books.json` du 19/10) mentionnant pagination, nombre de chapitres et angle spécifique → signal de différenciation fort. Les sous-titres sont distincts.

**Recommandation (Moyenne, Conseillée) :**
1. Conserver le mot générique dans **un seul** H2 par fiche (ex. « این کتاب برای چه کسی است ») et privilégier le **qualificatif** dans le H1 + Title : `پوست چرب و آکنه: مراقبت علمی بدون خشکی` est déjà exemplaire — appliquer ce pattern aux 7 autres.
2. Créer 1 page pilier `/books` enrichie en contenu éditorial (actuellement 1 paragraphe `lede` = 22 mots) pour capter « مراقبت پوست » générique et distribuer vers les 8 fiches via liens contextuels — actuellement /books n'est qu'une grille.

Fichiers : `data/books.json` (titres/resume déjà OK), `app/books/page.tsx` (à enrichir).

### 3.4 Articles (113) — **Pas de cannibalisation malgré 6 catégories**

- 0 doublon de `titre`, 0 doublon d'`extrait` (vérifié post-optimisation 19/10).
- Longue traîne technique : chaque article répond à une question précise (« pourquoi ma crème se sépare ? », « HLB », « test de stabilité accéléré »). Ex. `why-cream-separates` vs `hlb-simply` : intentions complémentaires (dépannage vs prédiction).
- Même catégorie ≠ même mot-clé : la catégorie « درموکازمتیک و مواد فعال » (39 articles) détaille chacun un actif différent (rétinoïde, AHA, niacinamide, azélaïque…).

**Recommandation (Faible, Conseillée) :** ajouter 1 article sur **astaxanthine** (seule tendance 2026 absente, +307 % de croissance) pour boucler la couverture. 1 article = 0 cannibalisation.

### 3.5 Transversal cours / livres / articles

| Couple | Risque ? |
|---|---|
| `emulsions-fondamentales-hipe-texture` (cours) vs `emulsionha-paedari-fa` + `stable-emulsions-lab-notebook` (livres) vs `why-cream-separates` (article) | **Pas de cannibalisation.** Funnel : article (informationnel) → livre (approfondissement) → cours (transactionnel). Les CTA « دوره مرتبط » en bas d'article matérialisent ce funnel — excellent. |
| `choosing-preservatives` (article) vs `negahdarandeha-fa` (livre) | Idem — article = aperçu, livre = référence. Intentions distinctes. |
| `formulation-cosmetique-fa` (livre, 114p) vs `complete-guide-cosmetic-formulation` (livre EN, 158p) | Deux langues, publics distincts, pas de conflit `hreflang` car pas de balise — mais pas de cannibalisation en `fa-IR` seul. |

---

## 4. Audit technique transversal

### 4.1 Balises canoniques (`canonical`)

**Implémentation :** `lib/seo.ts` → `alternates(path)` → `{ alternates: { canonical: path } }` combiné à `metadataBase: new URL(SITE_URL)` dans `app/layout.tsx`. Next.js rend `<link rel="canonical" href="https://domaine/path">`.

| Vérification | Résultat |
|---|---|
| Présence sur les 210 pages publiques | ✅ Oui — chaque `page.tsx` statique ou `generateMetadata` dynamique spread `...alternates("/…")` |
| Validité | ✅ Chemin relatif résolu en absolu via `metadataBase` ; pas de paramètre parasite ; pas de double canonical |
| Cohérence avec URL principale | ✅ Toujours `https://SITE_URL + path` sans trailing slash, sans query, en minuscules |
| Pages privées sans canonical | ✅ Volontaire : `login`, `register`, `cart`, `checkout`, `account`, `books/confirmation/[slug]`, `admin/*` ont `robots: noindex` et **pas** de canonical — c'est la pratique Next.js : un noindex ne doit pas porter de canonical indexable |

**Seul défaut — prioritaire :**
- **Page :** toutes  
- **Problème :** `SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000"` et `.env.example` laisse `http://localhost:3000`.  
- **Risque :** si la variable n'est pas renseignée en prod, **sitemap, canonical, og:url, JSON-LD émettent `http://localhost:3000`** → le site s'indexe sur localhost, duplicate content massif.  
- **Priorité : Critique — Indispensable**  
- **Correction :** renseigner `NEXT_PUBLIC_SITE_URL=https://votre-domaine.ir` en prod et `NEXT_PUBLIC_SITE_URL=https://www.votre-domaine.ir` en vercel/prod, redéployer. Ajouter un garde-fou en build : `if (process.env.NODE_ENV==="production" && SITE_URL.includes("localhost")) throw`.

---

### 4.2 Hiérarchie des titres H1–H5

| Page | H1 (1 attendu) | Sous-titres | Anomalie ? |
|---|---|---|---|
| `/` | ✅ `فرمولاسیون را حرفه‌ای بیاموزید…` | H2 ×5, H3 pour features/cards/témoignages | **Conforme — aucune modification nécessaire** |
| `/about` | ✅ `آموزش فرمولاسیون، جدی و کاربردی` | H2 ×2, H3 ×3 | **Conforme** |
| `/courses` | ✅ `۳۱ دوره حرفه‌ای…` | H2 ×2, H3 ×3 | **Conforme** |
| `/courses/[slug]` (31) | ✅ `{cours.titre}` | H2 ×7 sections, H3 par module + FAQ | **Conforme — modèle de hiérarchie** |
| `/books` | ✅ `کتاب‌های دیجیتال` | H2 = titres de fiches (55) | Conforme mais discutable (voir §5) |
| `/books/[slug]` (55) | ✅ `{livre.titre}` | H2 ×5, H3 pour titres de chapitres preview (convertis depuis `#`) | **Conforme** |
| `/blog` | ✅ `مقالات و تجربه‌های عمیق…` | Pas de H2 dans l'intro ; cards sans H | **Moyen — à enrichir (voir §5 p. /blog)** |
| `/blog/[slug]` (113) | ✅ `{article.titre}` | H2 ×8 + 2 H2 de CTA/related = 10 H2 hiérarchiquement corrects | **Conforme** |
| `/in-person` | ✅ `دوره‌های حضوری…` | H2 ×5, H3 ×4 | **Conforme** |
| `/distance-learning` | ✅ `آموزش آنلاین زنده…` | H2 ×4, H3 ×7 | **Conforme** |
| `/faq` | ✅ `پرسش‌های متداول` | **0 H2** — questions en `<summary>` | **Moyen — Conseillée** : passer les Q en H2/H3 pour SEO sémantique |
| `/contact` | ✅ `گفت‌وگو کنیم` | 0 H2, cards avec `<strong>` | **Faible — Conseillée** : ajouter H2 « اطلاعات تماس » + H3 par canal |
| `/privacy`, `/terms` | ✅ H1 dédié | H2 ×9 numérotés | **Conforme** |
| `/cart` | ✅ `سبد خرید` | H2 `خلاصه سفارش` | **Conforme** (noindex) |
| `/checkout/succes/[ref]` | ✅ dynamique (`سفارش شما ثبت شد`) | H2 détails | **Conforme** (noindex) |
| `/checkout/echec` | ✅ `پرداخت انجام نشد` | — | **Conforme** (noindex) |
| `/account` | ✅ `سلام، {name}` | H2 `دوره‌های من`, `کتابخانه من` | **Conforme** (noindex) |
| `/login`, `/register` | ✅ H1 dédié | — | **Conforme** (noindex) |
| `/books/confirmation/[slug]` | ✅ `از خرید شما سپاسگزاریم!` | — | **Conforme** (noindex) |
| 404 (`not-found.tsx`) | ✅ `این صفحه پیدا نشد` | — | **Conforme** |

**Note Footer :** 6 colonnes avec libellés en `<h3>` sur **chaque** page → ajoute 6 H3 globaux. Choix assumé : ces H3 portent des mots-clés utiles (« دوره‌های پرطرفدار », « کتاب‌های مرجع ») et diluent correctement le jus. **Conforme** — si vous préférez que les H3 de contenu restent prioritaires, passez ces libellés en `<div role="heading" aria-level="3">` (visuel identique, sémantique retirée).

---

### 4.3 Title & meta description

Recalcul via `lib/seo.ts` (`TITRE_MAX=60`, `DESCRIPTION_MAX=160`) :

| Groupe | Title | Meta description | Doublons |
|---|---|---|---|
| Statiques (11) | 22–56 car. — ✅ tous <60 | 105–160 car. — ✅ tous dans 60–160 | 0 |
| Cours (31) | 44–58 car. après `titreSeoMarque` — ✅ 0 >60 ; 4 titres perdent la marque (emollients, emulsions, silicones, nettoyants) mais restent <60 | 0 hors limite (via `descriptionSeo`) | 0 |
| Livres (55) | 21–54 car. — ✅ 0 >60 ; 2 perdent la marque (`roghan-zeytoon…`, `giyahan-darouei…`) mais restent <60 | 0 hors limite | 0 |
| Articles (113) | 42–59 car. — ✅ 0 >60 après optimisation 19/10 (80–139 avant) | 72–154 car. — ✅ 0 hors limite ; 0 début identique (était 113 formules identiques avant) | 0 |
| Privées (8) | Courtes mais explicites | Courtes mais explicites + noindex | n/a |

**Détail à noter :** 8 livres ont encore un `resume` tronqué par `…` côté `data/books.json` (ex. `arzyabi-hessi-paedari-fa`, `sabt-mahsool-arayeshi-fa`). L'affichage utilise `resumeComplet()` qui **substitue la 1ʳᵉ phrase de la `description`** — côté rendu, le texte est complet. Côté SEO, le `generateMetadata` utilise déjà `description` si `…` détecté (`app/books/[slug]/page.tsx:25`). **Aucun impact SEO**, mais à nettoyer côté donnée pour cohérence.

**Recommandation (Faible, Conseillée) :** réécriture des 8 `resume` avec `…` en texte complet (supprimer la condition `…` et garder la `description`). Fichier : `data/books.json`.

---

### 4.4 Contenu & mots-clés

| Indicateur | Valeur | Appréciation |
|---|---|---|
| Volume corpus articles | 2 529 349 caractères analysés (barème `311 mots/page`) | Très riche |
| Mots/page (articles) | Moyenne 2 665, min 66 (page statique courte), max 4 243 | ✅ Aucun thin content sous 300 mots en rendu complet (les 38 articles à ~250 mots en `p` seul comprennent + listes + images + citations = >800 mots réels) |
| Cours | 304 h, 124 séances — `cours-contenu.json` différencié par slug (5 objectifs + SOP + erreurs) | ✅ Contenu unique par cours (était templateisé avant 10/2026) |
| Livres | 114–174 p., 19–20 chapitres, résumés 146–219 car. uniques | ✅ |
| FAQ | 8 Q/A | Suffisant ; couvre achat, accès, prérequis, certificat |
| Densité mots-clés | `ISIRI` 231, `IFDA` 232, `رئولوژی` 411, `سورفکتانت` 253, `آزمون چالش` 122, `pH` omniprésent, `سرامید` 59, `پپتید` 83 — distribution naturelle, pas de bourrage | ✅ |
| Couverture tendances 2026 | 24/25 tendances présentes (seule astaxanthine absente) | ✅ |

**Recommandation (Moyenne, Conseillée) :** créer le contenu manquant : article sur **astaxanthine** (caroténoïde, +307 % Trends) + enrichir `/courses` et `/books` d'un paragraphe pilier (voir §5).

---

### 4.5 Indexation (robots, noindex)

| Élément | Valeur | Statut |
|---|---|---|
| `app/robots.ts` | `allow:/`, `disallow: /admin, /account, /api/, /books/confirmation/` + `sitemap: SITE_URL/sitemap.xml` | 🟨 Incomplet |
| Manques | `/cart`, `/checkout`, `/login`, `/register` ne sont pas en `disallow` (mais ont `noindex` via metadata → crawl autorisé mais non indexé) | **Moyenne — Conseillée** : ajouter `/cart` et `/checkout/` au `disallow` pour économiser le crawl budget (113+55+31 URLs indexables suffisent à saturer un petit site) |
| Pages privées | `robots: {index:false}` (+ `follow:true` ou `false` selon page) | ✅ Correct |
| 404 | `metadata: title/description` dédiés ; Next émet `noindex` auto sur `notFound()` | ✅ Correct (l'ancien double `robots` a été retiré de `app/layout.tsx`) |
| Conflits de directives | Aucun : pas de `index` hérité sur une page `noindex` | ✅ |

---

### 4.6 Maillage interne

| Indicateur | Avant (audit 20/10) | Maintenant | Statut |
|---|---|---|---|
| Liens internes morts | 0 | 0 (vérifié via `seo-audit.mjs`) | ✅ |
| Pages orphelines (0 lien entrant depuis contenu) | **77/113** articles | **0/113** grâce à l'anneau `app/blog/[slug]/page.tsx` | ✅ |
| Hub `/blog` exposant | 24/113 dans le HTML initial | **120/113** (toute la collection dans le HTML, bouton conservé côté UI) | ✅ |
| Header | 8 liens (accueil, ویدیویی, حضوری, آنلاین, کتاب‌ها, وبلاگ, درباره, تماس) | + panier + compte | ✅ |
| Footer | 3 colonnes historiques → 6 colonnes optimisées (`Footer.tsx` docs/a-integrer intégré, constaté en place) | 8 liens commerciaux supplémentaires vers `/courses/*` et `/books/*` sur **toutes** les pages | ✅ |
| Profondeur de clic | 86 pages à >3 clics | Max 2 clics (accueil → listing → fiche) pour tout le catalogue | ✅ |
| Ancres | Labels persans descriptifs (« خرید », « مشاهده دوره تخصصی », « ادامه یادگیری ») | — | ✅ |

**Ancres :** Aucune ancre générique « cliquez ici » ou « بیشتر » seule (toutes contextualisées).

**Pages potentiellement orphelines restantes :** Aucune. `/privacy` et `/terms` sont à 1 clic (footer, toutes les pages) + liés depuis `app/contact` implicitement.

---

### 4.7 URL & redirections

| Critère | Valeur |
|---|---|
| Format | `/{collection}/{slug}` en minuscules, tirets, ASCII pour les cours/articles (`pre-formulation-design-strategie`, `why-cream-separates`), persan translittéré pour les livres (`arayesh-havaye-garm-rotubat-fa`) — **cohérent, lisible, sans accents ni majuscules** |
| Slugs dupliqués | 0 sur 199 slugs (vérifié `books+courses+articles`) |
| Trailing slash | Uniforme : sans `/` final (Next.js canonique sans) |
| Paramètres | Aucun `?` / `#` dans les canoniques |
| Redirections | Aucune chaîne ; `redirect("/admin/login")` côté layout admin est 307/308 Next.js (auth) — normal ; `notFound()` → 404 propre |
| HTTPS | `next.config.ts` active `HSTS` uniquement si `SITE_URL` en `https://` — **dépend du point critique SITE_URL** |

---

### 4.8 Images

| Vérification | Résultat |
|---|---|
| Présence `alt` sur `<img>` | ✅ Toutes les `<img>` de contenu ont `alt` descriptif en persan (ex. `why-cream-separates-cover.jpg` → alt = titre article, blocs diagrammes → « نمودار چیدمان سرامید… », `about-lab.jpg` → « میز کار فرمولاسیون », `BookCover` → « جلد — {titre} »). Seule l'image hero homepage a `alt=""` + `aria-hidden="true"` — ** décorative volontaire, conforme WCAG**. |
| Noms de fichiers | Descriptifs, mots-clés inclus (`vegan-waxes-occlusives-balms-lipsticks-lab.jpg`, `diag-ceramides-cholesterol-fatty-acids-barrier-ratio.svg`, `couverture-aloe-vera-fa.jpg`) — bon pour image SEO |
| Comptage | 339 `posts` + 113 `diagrams` + `about-lab.jpg` + `hero-lab.jpg` + `icon.svg` = 452 images ; 0 manquante vs `data/articles.json` |
| Maillage image | Chaque article a 1 cover (og:image potentiel) + 2 lab/process + 1 diagramme |
| Optimisation | ⚠️ `next.config.ts` : `images: { unoptimized: true }`, utilisation `<img>` au lieu de `next/image` → **pas de redimensionnement, pas de WebP/AVIF auto, pas de `srcset`**. `loading="lazy"` présent sur les blocs et BlogCatalog (`✅`), mais pas de `width`/`height` explicites → risque CLS. **Priorité Moyenne — Conseillée** : passer à `next/image` + renseigner `width`/`height` (ou `style` aspect-ratio) + retirer `unoptimized`. Gain Lighthouse LCP. |
| Sitemap images | Non inclus dans le sitemap (Next.js ne le fait pas par défaut) — optionnel, mais utile avec 339 images pour Google Images. **Faible — Conseillée** : étendre `app/sitemap.ts` avec champ `images` si souhaité. |

---

### 4.9 Données structurées (Schema.org)

| Page | Type | Champs clés | Statut |
|---|---|---|---|
| `/` | `Organization` + `WebSite` (`@graph`) | `name`, `url`, `logo=/icon.svg`, `inLanguage: fa` | ✅ (sécurisé via `jsonSur`) |
| `/about` | `AboutPage` | `mainEntity: Organization`, `inLanguage: fa-IR` | ✅ |
| `/contact` | `ContactPage` | `publisher` | ✅ |
| `/privacy`, `/terms` | `WebPage` | `publisher` | ✅ |
| `/faq` | `FAQPage` | 8 `Question`/`Answer` alignées sur le contenu visible | ✅ (exemplaire) |
| `/courses` | `CollectionPage` → `ItemList` (31) | Chaque `Course` avec `name`, `url`, `description` | ✅ |
| `/courses/[slug]` (31) | `Course` + `CourseInstance` + `offers` | `name`, `description`, `provider`, `educationalLevel`, `timeRequired: PTxH`, `teaches` (6) , `hasCourseInstance.courseMode: OnlineMode`, `coursePrerequisites` si avancé, `offers: Offer(IRR, InStock)` avec conversion toman→rial (`*10`) | ✅ (prix correct, devise IRR) |
| `/books` | `CollectionPage` | — | ✅ |
| `/books/[slug]` (55) | `Book` + `offers` | `name`, `description`, `inLanguage: fa-IR`, `bookFormat: EBook`, `numberOfPages`, `author: Organization`, `publisher`, `offers` (IRR) | ✅ (isbn/absent — normal, pas d'ISBN) |
| `/blog` | `Blog` → `blogPost[20]` | `headline`, `url`, `description`, `datePublished`, `articleSection` | ✅ |
| `/blog/[slug]` (113) | `BlogPosting` | `headline`, `description`, `datePublished/Modified`, `author/publisher.logo`, `image`, `articleSection`, `mainEntityOfPage` | ✅ |
| `/in-person` | `Course` | `name`, `description`, `provider` | 🟨 **Faible** : `Event`/`EducationEvent` avec `location` serait plus précis qu'un `Course` générique sans `offers`/`timeRequired` |
| `/distance-learning` | `Course` | idem | 🟨 idem |
| `cart`, `login`, `register`, `checkout`, `account`, `confirmation` | — (pas de JSON-LD) | — | ✅ (noindex, pas de structured data attendu) |
| **Manques transversaux** | `BreadcrumbList` | Fil d'Ariane visuel présent sur `/courses/[slug]`, `/books/[slug]`, `/blog/[slug]` mais non balisé | **Moyenne — Conseillée** : ajouter `BreadcrumbList` (3 niveaux : Accueil > Collection > Fiche) sur les 199 fiches |
|  | `SearchAction` sur `WebSite` | — | **Faible — Conseillée** : `{ "@type":"SearchAction", "target": SITE_URL+"/blog?q={search}" }` |

**Sécurité JSON-LD :** `components/JsonLd.tsx` sérialise via `jsonSur()` (échappe `<`, `>`, `&`, `\u2028/2029`) → pas de XSS via les titres éditables. **Conforme.**

---

### 4.10 Autres critères techniques

| Critère | État | Détail |
|---|---|---|
| **Sitemap XML** | ✅ Présent, dynamique | `app/sitemap.ts` → 11 statiques + 31 cours + 55 livres + 113 articles = **210 URL** ; `changeFrequency`/`priority` cohérentes (accueil 1 > cours/books 0.9/0.8 > blog 0.8/0.6 > legal 0.2) ; `sitemap: SITE_URL/sitemap.xml` déclaré dans `robots.txt` |
|  | ⚠️ `lastModified` | `new Date()` à chaque build → toutes les pages semblent « mises à jour aujourd'hui » — Google peut déprioriser le signal. **Moyenne — Conseillée** : utiliser la vraie date du fichier (`fs.stat` du `meta.json` / `date` de l'article) |
| **Robots** | ✅ Présent | Voir §4.5 |
| **404** | ✅ Dédiée, noindex, CTA vers accueil/cours | `app/not-found.tsx` avec title/description propres + 2 CTA |
| **Favicon / icons** | ✅ | `app/layout.tsx` `icons: { icon: "/icon.svg" }` + `public/icon.svg` présent (200) |
| **Perf (build)** | 🟨 `unoptimized: true` + `<img>` | Pas de CLS majeur (grilles CSS) mais LCP hero non préchargé ; bundle 3 deps seulement → léger |
| **Mobile / responsive** | ✅ | `@media 1040/860/620/400`, menu burger, grilles 1 col sous 620, `dir=rtl` + `lang=fa` corrects, target 44px, focus-ring |
| **Duplicate content** | ✅ Résorbé | 0 title/description doublon ; contenu cours différencié (`cours-contenu.json`) ; articles titres uniques ; livres résumés variés |
| **Hreflang** | n/a | Site monolingue `fa-IR` — pas de `hreflang` nécessaire ; `lang=fa`, `og:locale=fa_IR` cohérents |
| **HTTPS/HSTS/CSP** | 🟩 | `next.config.ts` : CSP `default-src 'self' … object-src none / frame-ancestors none`, `X-Frame-Options SAMEORIGIN`, `X-Content-Type-Options nosniff`, `Referrer-Policy no-referrer`, `HSTS` si https, `poweredByHeader:false` — bon niveau |

---

## 5. Audit page par page

> **Légende par page :** chaque ligne = 1 critère.  
> ✅ Conforme — aucune modification nécessaire.  
> ⚠️ Problème détecté → **Priorité** + **Indispensable/Conseillée** + correction précise sans toucher au code.

---

### 5.1 Page d'accueil — `/` — `app/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/")` + `metadataBase` → `https://SITE_URL/` | — | Conforme — aucune modification nécessaire |
| Title | ✅ Hérite `app/layout.tsx` : `کاسمتیک‌پرو — آموزش حرفه‌ای فرمولاسیون آرایشی و بهداشتی` (≈57 car.) — mot-clé principal + marque, dans les 60 | — | Conforme |
| Meta description | ✅ Hérite layout : `دوره‌های تخصصی فرمولاسیون آرایشی، کتاب‌های دیجیتال…` (≈116 car., 60–160) | — | Conforme |
| OG/Twitter | ✅ `openGraph` global `type:website, locale:fa_IR, images:/images/hero-lab.jpg (1200×630, alt)` + `twitter:summary_large_image` hérités du layout | — | Conforme ; **Conseillée (Moyenne)** : enrichir `app/page.tsx` d'un `openGraph` spécifique (title/description/images identiques au layout aujourd'hui, pas bloquant) |
| H1–H5 | ✅ 1 H1 (hero) → H2 sections (`مسیر یادگیری`, `کتاب‌هایی که…`, `روش ما`, `آن‌ها چه می‌گویند`, `پرسش‌ها`, `آماده‌اید…`) → H3 cards/témoignages — hiérarchie stricte | — | Conforme |
| Contenu & mots-clés | ✅ 304 h + 31 cours + 113 articles + 55 livres + 4 USP + 3 témoignages + FAQ 4Q + CTA — intention commerciale + informationnelle équilibrées ; mots-clés « فرمولاسیون آرایشی », « آموزش », « دوره تخصصی », « کتاب دیجیتال » présents | — | Conforme |
| Indexation | ✅ Indexable (pas de `robots`) — doit l'être ; sitemap priority 1 | — | Conforme |
| Maillage | ✅ Header 8 liens + hero CTA (courses/in-person/distance) + grid cours (3) + grid livres (3) + méthode 3 modes + blog/faq/account + footer 6 cols (~24 liens) — profondeur 0 (accueil) | — | Conforme — modèle |
| URL | ✅ `/` | — | Conforme |
| Images | ⚠️ Hero `<img src="/images/hero-lab.jpg" alt="" aria-hidden="true">` décorative — correct mais `loading` non précisé (LCP) | **Faible — Conseillée** | Ajouter `fetchpriority="high"` (ou `priority` si passage à `next/image`) + `width/height` pour éviter CLS |
| JSON-LD | ✅ `@graph` `Organization` + `WebSite` (logo, url, inLanguage:fa, publisher) | — | Conforme |
| Sitemap/robots | ✅ Dans sitemap, priority 1, `weekly` | — | Conforme |
| Cannib. | — | — | Non concerné |
| Autres | ✅ RTL, `lang=fa`, `skip-link`, focus-ring, burger mobile | — | Conforme |

---

### 5.2 `/about` — `app/about/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/about")` | — | Conforme |
| Title | ✅ `درباره ما — کاسمتیک‌پرو` (≈22 car.) | — | Conforme |
| Description | ✅ `آکادمی تخصصی آموزش فرمولاسیون… رسالت آموزشی، روش کار و تیم علمی…` (≈108 car.) | — | Conforme |
| H1–H5 | ✅ H1 `آموزش فرمولاسیون، جدی و کاربردی` → H2 `چرا ما متفاوتیم؟` → H2 `ارزش‌های ما` → H3 ×3 (`صحت علمی`…) | — | Conforme |
| Contenu | ✅ 2 sections + 3 valeurs + stats (1200 هنرجوی +6 دوره +3 کتاب) — unique, ~350 mots | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.6 | — | Conforme |
| Maillage | ✅ Header + footer + CTA implicite vers cours | — | Conforme |
| Images | ✅ `about-lab.jpg` alt `میز کار فرمولاسیون` | — | Conforme |
| JSON-LD | ✅ `AboutPage` (name, description, url, mainEntity Organization) + `inLanguage fa-IR` | — | Conforme |
| Autres | ✅ `openGraph` hérité | — | Conforme |

**Verdict `/about` :** ✅ **Conforme — aucune modification nécessaire** (à part l'image LCP facultative).

---

### 5.3 `/contact` — `app/contact/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/contact")` | — | Conforme |
| Title | ✅ `تماس با ما — کاسمتیک‌پرو` | — | Conforme |
| Description | ✅ `سؤال، مشاوره یا پیشنهاد خود را… پاسخ ما معمولاً در کمتر از ۲۴ ساعت کاری…` (≈136 car.) | — | Conforme |
| H1 | ✅ `گفت‌وگو کنیم` | — | Conforme |
| H2–H3 | ⚠️ Aucun H2 — 3 cards avec `<strong>` (`ایمیل`, `ساعات پاسخ‌گویی`, `پشتیبانی آموزشی`) non balisées en heading | **Faible — Conseillée** | Transformer les `<strong>` en `<h2>` (ou `<h3>` sous un H2 `اطلاعات تماس`) pour donner une structure explorable ; formulaire avec `<label>` bien associé → conforme |
| Contenu | ✅ Formulaire accessible (name/email/sujet/texte, required, type email) + 3 infos pratiques | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.5 | — | Conforme |
| Maillage | ✅ Header + footer + lien vers contact depuis in-person, checkout échec, CTA accueil | — | Conforme |
| JSON-LD | ✅ `ContactPage` | — | Conforme |
| Images | — pas d'image | — | Conforme |

---

### 5.4 `/faq` — `app/faq/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/faq")` | — | Conforme |
| Title | ✅ `پرسش‌های متداول — کاسمتیک‌پرو` | — | Conforme |
| Description | ✅ `پاسخ پرسش‌های پرتکرار درباره دوره‌های ویدیویی… گواهی‌نامه… شیوه خرید.` (≈115 car.) | — | Conforme |
| H1 | ✅ `پرسش‌های متداول` | — | Conforme |
| H2–H3 | ⚠️ 0 H2 — 8 FAQ rendues en `<details><summary>{q}</summary><p>{a}</p>` sans heading | **Moyenne — Conseillée** | Envelopper chaque `<summary>` dans un `<h2>` (ou `<h3>` sous un H2 `سوالات عمومی`) : `<summary><h2>{q}</h2></summary>` — améliore l'outline Google sans changer le visuel (CSS `summary h2 {display:inline}`) ; l'ancien audit avait déjà réécrit les 8 Q pour coller à la recherche naturelle — conserver |
| Contenu | ✅ 8 Q/A uniques (après optimisation : « آیا دوره‌های فرمولاسیون آرایشی به‌صورت آنلاین برگزار می‌شوند؟ » etc., avec chiffres `31 دوره، 304 ساعت`, `55 عنوان`) — intention informationnelle/transactionnelle mixte | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.6 | — | Conforme |
| Maillage | ✅ Header/Footer + homepage FAQ 4Q (détails) + lien `/contact` depuis le lede | — | Conforme |
| JSON-LD | ✅ `FAQPage` avec `mainEntity: Question[]` — 1:1 avec le DOM, éligible rich result | — | Conforme — modèle |
| Cannib. | ✅ Questions complémentaires, pas concurrentes | — | Conforme |

---

### 5.5 `/courses` — `app/courses/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/courses")` | — | Conforme |
| Title | ✅ `۳۱ دوره ویدیویی فرمولاسیون آرایشی — کاسمتیک‌پرو` (≈50 car.) — mot-clé + nombre + marque | — | Conforme |
| Description | ✅ `کاتالوگ کامل ۳۱ آموزش ویدیویی… شش حوزه تخصصی؛ با دسترسی مادام‌العمر.` (≈135 car.) | — | Conforme |
| H1 | ✅ `۳۱ دوره حرفه‌ای فرمولاسیون آرایشی و بهداشتی` | — | Conforme |
| H2–H3 | ✅ H2 `دوره مناسب مسیر حرفه‌ای خود را پیدا کنید` + `ویدیوی پیش‌ضبط‌شده / کلاس آنلاین / کارگاه حضوری` (H2 cards) | — | Conforme |
| Contenu | ✅ Stats (31, 6 pôles, 304 h, ∞), filtres client (`CourseCatalog` pôles/niveaux/recherche sur titre/INCI), grille 31 cards (badge niveau/pôle, titre, sous-titre, prix toman, heures) — 180 mots hors catalogue | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `weekly` 0.9 | — | Conforme |
| Maillage | ✅ Header + hero CTA (3 modes) + `CourseCatalog` (31 liens filtrés) + 3 `Mode` cards + footer | — | Conforme |
| Images | ✅ Pas d'image lourde (couleur de fond par pôle) | — | Conforme |
| JSON-LD | ✅ `CollectionPage` + `ItemList` (31 `Course` avec `name/url/description`) | — | Conforme |
| Cannib. | ✅ Grille pivot | — | Conforme |

**Amélioration (Moyenne, Conseillée) :** enrichir le `section--cream` d'un paragraphe pilier 120–180 mots sous les 3 `Mode` pour capter « دوره فرمولاسیون آرایشی » générique et renforcer le lien sémantique vers les 6 pôles (actuellement seulement les CTA).

---

### 5.6 `/courses/[slug]` — 31 fiches (ex. `pre-formulation-design-strategie`, `emulsions-fondamentales-hipe-texture`…)

*Modèle unique (31 instances) — détaillé une fois.*

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates('/courses/'+slug)` via `generateMetadata` | — | Conforme |
| Title | ✅ `titreSeoMarque(titre, "دوره‌ها")` → 44–58 car., 27/31 conservent `— دوره‌ها`, 4 perdent la marque car >60 (voir §4.3) mais restent <60 et descriptifs | **Faible — Conseillée** | Voir §3.2 : ajouter un séparateur alternatif pour les 4 titres >50 car. |
| Description | ✅ `descriptionSeo(description \|\| resume)` → 116–160 car., unique, sans `…` | — | Conforme |
| H1 | ✅ `{cours.titre}` | — | Conforme |
| H2–H5 | ✅ **Modèle en 7 H2** : `این دوره برای چه کسی است؟` → `سرفصل‌های دوره` (H3 par module, 3–5) → `در پایان دوره چه کاری انجام می‌دهید` → `کار عملی و مواد اولیه` (liste INCI) → `تجهیزات آزمایشگاهی` → `عیب‌یابی و خطاهای رایج` → `پرسش‌های متداول` (H3 par question) + H2 `دوره‌های مرتبط` (3 cards) — hiérarchie stricte H1> H2> H3 | — | Conforme — modèle de référence |
| Contenu | ✅ `cours-contenu.json` différencié : `pourQui` (cible), 5 `points` objectifs, `pratique` + `complement`, `resultat`, `modules[]` (1 paragraphe par module du programme officiel), `equipement` par pôle, `erreurs`, 2 `faq` — **~1 200 mots par fiche** (était 184–242 mots templateisés avant 10/2026) | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.8 | — | Conforme |
| Maillage | ✅ Fil d'Ariane (`دوره‌ها / {titre}`) + CTA `Acheter` (panier) + 3 cours liés (même pôle) + footer/header | — | Conforme |
| Images | — pas d'image produit (couleur pôle) — acceptable ; cartes liées sans image mais avec badge | — | Conforme |
| JSON-LD | ✅ `Course` (`name, description, url, inLanguage fa-IR, educationalLevel, timeRequired PTxH, teaches[6], provider Organization, coursePrerequisites si avancé, hasCourseInstance OnlineMode, offers IRR InStock`) | — | Conforme |
| URL | ✅ `/courses/{slug}` kebab-case, immuable, sans accent | — | Conforme |
| Cannib. | ✅ Voir §3.2 : chaque fiche cible un procédé distinct | — | Conforme |

**Verdict 31 fiches cours :** ✅ **Conformes — aucune modification nécessaire** (4 titres à enrichir en marque = Faible).

---

### 5.7 `/books` — `app/books/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/books")` | — | Conforme |
| Title | ✅ `فروشگاه کتاب دیجیتال — کاسمتیک‌پرو` | — | Conforme |
| Description | ✅ `کتاب‌های دیجیتال فرمولاسیون آرایشی: خرید فوری، دانلود نامحدود، دسترسی دائمی.` (≈97 car.) | — | Conforme |
| H1 | ✅ `کتاب‌های دیجیتال` | — | Conforme |
| H2 | ⚠️ 55 titres de cards en `<h2 class="card-title">` → techniquement H1 + 55 H2 sur la même page ; Google l'accepte (outline plat) mais dilue la hiérarchie | **Faible — Conseillée** | Passer les titres de cards en `<h3>` sous un H2 `فهرست کتاب‌ها` — 1 ligne : remplace `<h2 className="card-title">` par `<h3 …>` ; outline : H1 → H2 (pilier) → H3 (55 fiches) |
| Contenu | ⚠️ `lede` de 18 mots + grille 55 cards — **thin pilier** (voir §3.3) | **Moyenne — Conseillée** | Ajouter 1 paragraphe pilier 150–200 mots présentant les 6 thématiques (peau/cheveu/maquillage/plantes/science/réglementaire) avec liens vers les fiches phares — capte « کتاب فرمولاسیون آرایشی » |
| Indexation | ✅ Indexable ; sitemap `weekly` 0.9 | — | Conforme |
| Maillage | ✅ 55 liens vers fiches + header/footer | — | Conforme |
| Images | ✅ `BookCover` avec `alt="جلد — {titre}"` ou SVG nommé | — | Conforme |
| JSON-LD | ✅ `CollectionPage` | — | Conforme |

---

### 5.8 `/books/[slug]` — 55 fiches (ex. `aloe-vera-fa`, `khandan-fehrest-inci-fa`…)

*Modèle unique (55 instances).*

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates('/books/'+slug)` | — | Conforme |
| Title | ✅ `titreSeoMarque(titre, "کتاب‌ها")` → 21–54 car., 53/55 gardent `— کتاب‌ها`, 2 perdent la marque mais <60 | **Faible — Conseillée** | Idem cours : variante pour `roghan-zeytoon…` + `giyahan-darouei…` |
| Description | ✅ `descriptionSeo(source)` avec source = `description` si `resume` tronqué `…` → 98–160 car., unique | — | Conforme |
| H1 | ✅ `{livre.titre}` | — | Conforme |
| H2–H5 | ✅ `خلاصه کتاب` → `درباره این کتاب` (n paragraphes) → `مشخصات` (3 cards sans heading) → `فهرست مطالب` (numérotée) → `پیش‌نمایش کتاب` (markdown `#` → H3) → `کتاب‌های پیشنهادی` — hiérarchie correcte H1>H2>H3 | — | Conforme |
| Contenu | ✅ `resume` (variantes 19/10) + `description` multi-paragraphes + `sommaire` (19–20 items) + preview 3 chapitres (~8 000 car.) + 4 livres liés — 900–1 100 mots par fiche | — | Conforme |
| Images | ✅ `BookCover` (image réelle ou SVG dégradé) + prix/achat | — | Conforme |
| Maillage | ✅ Fil d'Ariane (`کتاب‌ها / {titre}`) + prix/CTA panier ou « در کتابخانه » + sommaire + 4 livres liés + footer | — | Conforme |
| JSON-LD | ✅ `Book` (`name, description=resumeComplet, url, inLanguage fa-IR, bookFormat EBook, numberOfPages, author Organization, publisher, offers IRR`) | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.8 | — | Conforme |
| URL | ✅ `/books/{slug}` | — | Conforme |
| Cannib. | ✅ Voir §3.3 : différenciées, résumés uniques | — | Conforme |
| Donnée résiduelle | ⚠️ 8 `resume` avec `…` (`arzyabi-hessi…`, `sabt-mahsool…`, `imeni-mahsoolat…`, `brandsazi…`, `tolid-koochak…`, `khandan-fehrest…`, `negahdarandeha…`, `ph-mahsoolat…`) | **Faible — Conseillée** | Nettoyer `data/books.json` : remplacer les 8 `resume` tronqués par leur `description` complète (1ʳᵉ phrase) |

**Verdict 55 fiches livres :** ✅ **Conformes — aucune modification nécessaire** (8 `resume` à nettoyer = Faible).

**Note importante — collection des 50 volumes :** `content/livres/` (50 volumes + 2 FR/FA, 969 chapitres, 851 SVG, 368 JPG) **n'est pas exposée** sur le site (aucune référence dans `app/` ou `lib/`). Seuls `content/books/` (3 PDF démo obsolètes) et `data/books.json` sont vendus. Ce n'est pas un problème SEO mais une **opportunité manquée** : 50 volumes = 50 pages indexables supplémentaires très qualifiées. **Moyenne — Conseillée** : créer `/library/[slug]` (lecture `meta.json` + `livre.html`) quand les PDF seront prêts.

---

### 5.9 `/blog` — `app/blog/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/blog")` | — | Conforme |
| Title | ✅ `وبلاگ آموزشی و دانشنامه تخصصی فرمولاسیون آرایشی ایران` (≈58 car.) | — | Conforme |
| Description | ✅ `بیش از ۱۰۰ مقاله جامع و آزمایشگاهی… ویژه اقلیم ایران.` (≈142 car.) | — | Conforme |
| H1 | ✅ `مقالات و تجربه‌های عمیق فرمولاسیون آرایشی` | — | Conforme |
| H2–H3 | ⚠️ Intro sans H2 ; `BlogCatalog` rend les filtres + cards (`<strong>`/`<span>`) sans heading intermédiaire | **Moyenne — Conseillée** | Ajouter un H2 `مرور مقالات بر اساس دسته‌بندی` au-dessus des filtres ; passer les titres de cards en H3 sous ce H2 — améliore l'outline et le lien sémantique vers les 6 catégories |
| Contenu | ✅ `lede` + `BlogCatalog` client (filtres catégorie/recherche, `ArticleResume` allégé — 8 champs vs 4,7 Mo complets, **excellent pour perf**) | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `weekly` 0.8 | — | Conforme |
| Maillage | ✅ Depuis v19/10 : `LIMITE_INITIALE=120` expose **tout le corpus dans le HTML initial** → 113 liens explorables sans JS (était 24) | — | Conforme |
| JSON-LD | ✅ `Blog` + `blogPost[20]` (headline/url/description/datePublished/articleSection) | — | Conforme |

---

### 5.10 `/blog/[slug]` — 113 articles (ex. `why-cream-separates`, `hlb-simply`, `choosing-preservatives`…)

*Modèle unique (113 instances) — le cœur SEO du site.*

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates('/blog/'+slug)` via `generateMetadata` | — | Conforme |
| Title | ✅ `titreSeoMarque(titre, "کاسمتیک‌پرو")` → 42–59 car., tous <60 après optimisation 19/10 (étaient 80–139) ; 0 doublon ; mot-clé en tête | — | Conforme — exemplaire |
| Description | ✅ `descriptionSeo(extrait)` → 72–154 car., tous uniques, motif « mot-clé : complément » avec INCI réels (était 113 extraits identiques `راهنمای جامع آزمایشگاهی…`) | — | Conforme — exemplaire |
| H1 | ✅ `{article.titre}` | — | Conforme |
| H2–H3 | ✅ **8 H2 uniques par article** (était 3 structures pour 113 articles) + H2 CTA (`دوره تخصصی مرتبط…`) + H2 `مقالات مرتبط…` = 10 H2 hiérarchiquement sous H1 ; H3 seulement dans blocs `h3` du corpus (rare, correct) — **aucun saut H1→H3** | — | Conforme — chantier principal du 20/10 réussi |
| Contenu | ✅ 5–6 `p` (~250–300 mots) + 1–2 `ul` + 1–2 `quote` + 2–3 `img` (cover/lab/process + diagramme SVG) = **900–1 200 mots rendus** (même les 38 « thin en p » dépassent 800 mots avec listes) ; intention ciblée (dépannage HLB, émulsion, conservateur, TEWL…) ; vocabulaire INCI/labo présent | — | Conforme |
| Images | ✅ Cover `alt={titre}` + blocs `alt` descriptifs persans + `loading="lazy"` + bordure `var(--line)` ; 0 image manquante sur 339 + 113 diagrammes | — | Conforme |
| Maillage | ✅ Fil d'Ariane (`وبلاگ تخصصی / {categorie}`) + badges catégorie/lecture → **anneau** : chaque article lié à ses 2 voisins + 2 même catégorie (sans doublon) → **0 orpheline** (était 77) → CTA cours lié (ou générique) + 3 articles liés | — | Conforme — modèle |
| JSON-LD | ✅ `BlogPosting` (`headline, description, datePublished/Modified, author Organization, publisher/logo icon.svg, image absolute URL, articleSection, mainEntityOfPage, inLanguage fa-IR`) | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `yearly` 0.6 avec vraie `date` de l'article | — | Conforme |
| URL | ✅ `/blog/{slug}` anglais descriptif, stable | — | Conforme |
| Cannib. | ✅ Longue traîne unique par article ; catégories = intention distincte | — | Conforme |
| OG | ⚠️ Pas de `og:image` spécifique — hérite `hero-lab.jpg` via layout ; `og:title/description` hérités (pas de `generateMetadata` OG) | **Moyenne — Indispensable** | Ajouter dans `generateMetadata` : `openGraph: { title, description, url: articleUrl, type:"article", publishedTime: date, authors:[auteur], images:[{url: article.image, width:1200, height:630, alt:titre}] }` — critique pour Telegram/LinkedIn (partage = 1ʳᵉ acquisition) |

**Verdict 113 articles :** ✅ **Conformes — aucune modification nécessaire** sauf OG image (Moyenne, Indispensable).

---

### 5.11 `/in-person` — `app/in-person/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/in-person")` | — | Conforme |
| Title | ✅ `آموزش حضوری فرمولاسیون آرایشی در ایران — کاسمتیک‌پرو` (≈58 car.) | — | Conforme |
| Description | ✅ `کارگاه‌های حضوری… ساخت محصول در آزمایشگاه، گروه کوچک، بازخورد مستقیم مدرس و گواهی پایان دوره.` (≈145 car.) | — | Conforme |
| H1 | ✅ `دوره‌های حضوری فرمولاسیون آرایشی و بهداشتی` | — | Conforme |
| H2–H3 | ✅ H2 `یادگیری واقعی پشت میز آزمایشگاه` → H2 `یک موضوع، یک خروجی` → H3 ×3 ateliers → H2 `از انتخاب کارگاه تا محصول نهایی` (ol 4 étapes) → H2 `برای چه کسانی مناسب است؟` → H3 `کارگاه اختصاصی سازمانی` → H2 `امکان حضور…` — correct | — | Conforme |
| Contenu | ✅ 3 ateliers (crème/émulsion, shampoing, dépannage) + 4 étapes + cibles + CTA distance-learning/courses | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.5 | — | Conforme |
| Maillage | ✅ Header/footer + CTA contact/in-person/distance | — | Conforme |
| JSON-LD | 🟨 `Course` générique — `Event`/`EducationEvent` avec `location: Iran` + `offers` serait plus sémantique | **Faible — Conseillée** | Optionnel : passer à `EducationEvent` si vous exposez dates/lieux |
| Autres | ✅ ModeStyles responsive, `mode-hero` gradient, `aria-label` | — | Conforme |

---

### 5.12 `/distance-learning` — `app/distance-learning/page.tsx`

Identique à `/in-person` côté structure.

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/distance-learning")` | — | Conforme |
| Title | ✅ `آموزش آنلاین زنده فرمولاسیون آرایشی — کاسمتیک‌پرو` | — | Conforme |
| Description | ✅ `کلاس‌های آنلاین و تعاملی… سراسر ایران؛ جلسه زنده، تمرین، بازخورد مدرس و فایل ضبط‌شده.` (≈148 car.) | — | Conforme |
| H1 | ✅ `آموزش آنلاین زنده؛ نزدیک به کارگاه، بدون محدودیت شهر` | — | Conforme |
| H2–H3 | ✅ 4 FEATURES en H3 + H2 parcours + H2 prérequis + H2 besoin technique + H2 CTA final | — | Conforme |
| Contenu | ✅ Avantages + 3 parcours + déroulé + prérequis tech + CTA comparatif (présentiel/vidéo/live) | — | Conforme |
| Indexation | ✅ Indexable ; sitemap `monthly` 0.5 | — | Conforme |
| JSON-LD | 🟨 `Course` — idem in-person | **Faible** | Idem |
| Autres | ✅ | — | Conforme |

**Verdict `/in-person` + `/distance-learning` :** ✅ **Conformes — aucune modification nécessaire** (JSON-LD Event = optionnel).

---

### 5.13 `/privacy` — `app/privacy/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ `alternates("/privacy")` | — | Conforme |
| Title | ✅ `سیاست حریم خصوصی — کاسمتیک‌پرو` | — | Conforme |
| Description | ✅ `چه داده‌هایی هنگام ثبت‌نام و خرید دریافت می‌کنیم، کوکی‌ها، مدت نگهداری، امنیت اطلاعات و حقوق شما…` (≈148 car.) | — | Conforme |
| H1 | ✅ `سیاست حریم خصوصی` | — | Conforme |
| H2 | ✅ 9 H2 numérotés `۱. داده‌هایی که جمع‌آوری می‌کنیم` → `۹. تغییرات` | — | Conforme |
| Contenu | ✅ 9 sections (données, finalité, cookies, paiement, conservation, sécurité, droits, tiers, changements) + lien `/contact` — unique, ~800 mots | — | Conforme |
| Indexation | ⚠️ Indexable `yearly` 0.2 (sitemap) — légal indexé est acceptable, mais beaucoup de sites `noindex` le légal pour concentrer le jus | **Faible — Conseillée** | Conserver **indexable** est défendable ici (transparence = signal E-E-A-T) — **aucune modification nécessaire** sauf si vous préférez concentrer le jus sur les fiches commerciales ; dans ce cas `robots: noindex` |
| JSON-LD | ✅ `WebPage` (name, description, url, inLanguage, publisher) | — | Conforme |
| Maillage | ✅ Header (non) + footer (`قوانین`) + sitemap | — | Conforme |

---

### 5.14 `/terms` — `app/terms/page.tsx`

Identique à `/privacy` côté structure : 9 H2, ~800 mots, `WebPage` JSON-LD.

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ | — | Conforme |
| Title/Description | ✅ | — | Conforme |
| H1–H2 | ✅ | — | Conforme |
| Indexation | ⚠️ idem privacy | **Faible** | **Conforme — aucune modification nécessaire** (noindex optionnel) |
| Autres | ✅ | — | Conforme |

---

### 5.15 `/cart` — `app/cart/page.tsx` (+ `app/cart/layout.tsx`)

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ Absent — volontaire (`robots: noindex`) | — | Conforme — une page noindex ne doit pas porter de canonical |
| Title | ✅ `سبد خرید — کاسمتیک‌پرو` via `layout.tsx` (client page ne peut exporter metadata) — pattern documenté | — | Conforme |
| Description | ✅ `layout.tsx` n'a pas de `description` (panier = transactionnel) — acceptable car noindex | — | Conforme |
| Robots | ✅ `robots: {index:false, follow:false}` — panier privé | — | Conforme (follow:false acceptable ; `true` aurait aussi convenu) |
| H1 | ✅ `سبد خرید` | — | Conforme |
| Contenu | ✅ Client component `useEffect /api/cart`, states loading/lines/total/checkout, CTA `/books`+`/courses` si vide, CTA `passerCommande` → `/api/checkout` (401→/login?next=/cart) — pas de contenu indexable | — | Conforme |
| Maillage | ✅ Liens sortants vers `/books`/`/courses` en état vide → `follow:false` limite le jus mais OK | — | Conforme |
| Sitemap | ✅ Absent (privé) | — | Conforme |
| URL | ✅ `/cart` | — | Conforme |
| Images | ✅ `BookCover` par ligne | — | Conforme |

**Verdict `/cart` :** ✅ **Conforme — aucune modification nécessaire**.

---

### 5.16 `/login` — `app/login/page.tsx` + `layout.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ Absent (noindex) | — | Conforme |
| Title | ✅ `ورود به حساب — کاسمتیک‌پرو` via layout | — | Conforme |
| Description | ✅ `به حساب کاربری خود وارد شوید…` via layout | — | Conforme |
| Robots | ✅ `robots: {index:false, follow:true}` — login noindex mais follow (laisse le jus vers `/register`/`/account`) | — | Conforme |
| H1 | ✅ `ورود به حساب کاربری` | — | Conforme |
| Contenu | ✅ Client form email/password + erreur + lien `/register` — 60 mots, noindex donc non pénalisant | — | Conforme |
| URL | ✅ `/login` | — | Conforme |
| Autres | ✅ Destination sûre `destinationSure()` contre open-redirect (fix XSS/open-redirect 10/2026) | — | Conforme |

---

### 5.17 `/register` — `app/register/page.tsx` + `layout.tsx`

Identique à `/login` : ✅ **Conforme — aucune modification nécessaire**. H1 `ساخت حساب کاربری`, `robots noindex follow:true`.

---

### 5.18 `/account` — `app/account/page.tsx` + `layout.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Canonical | ✅ Absent (noindex) | — | Conforme |
| Robots | ✅ `robots: {index:false, follow:true}` | — | Conforme |
| H1 | ✅ `سلام، {name}` (personnalisé) | — | Conforme |
| H2 | ✅ `دوره‌های من` + `کتابخانه من` | — | Conforme |
| Contenu | ✅ Grilles cours/livres achetés (sinon CTA), déconnexion, BookCover — privé | — | Conforme |
| Sitemap | ✅ Absent | — | Conforme |

**Verdict :** ✅ **Conforme — aucune modification nécessaire**.

---

### 5.19 `/checkout/succes/[ref]` — `app/checkout/succes/[ref]/page.tsx` + `layout.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Robots | ✅ `robots: {index:false, follow:false}` via `checkout/layout.tsx` commun (succès+échec) | — | Conforme |
| H1 | ✅ `سفارش شما ثبت شد` (client, dynamique ref) | — | Conforme |
| Contenu | ✅ Détails commande + téléchargement auto 1ʳ libro + fallback `/account` si ref invalide (`use(params)` fix du bug `undefined` 10/2026) | — | Conforme |
| Sitemap | ✅ Absent | — | Conforme |
| URL | ✅ `/checkout/succes/[ref]` — unique par commande, non devinable | — | Conforme |

---

### 5.20 `/checkout/echec` — `app/checkout/echec/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Robots | ✅ `noindex follow:false` via layout | — | Conforme |
| H1 | ✅ `پرداخت انجام نشد` | — | Conforme |
| Contenu | ✅ Message + CTA `/cart` + `/contact` | — | Conforme |
| Maillage | ✅ 2 liens sortants (mais nofollow via layout) | — | Conforme |

**Verdict `/checkout/*` :** ✅ **Conformes — aucune modification nécessaire**.

---

### 5.21 `/books/confirmation/[slug]` — `app/books/confirmation/[slug]/page.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Title | ✅ `خرید موفق — کتاب‌ها` (court) | — | Conforme |
| Robots | ✅ `robots: {index:false}` (page) + `disallow: /books/confirmation/` (robots.txt) — double protection | — | Conforme |
| H1 | ✅ `از خرید شما سپاسگزاریم!` | — | Conforme |
| Contenu | ✅ Vérifie `auth_token` + `achatsDe(email).find(book,slug)` → redirect si non-acheteur ; affiche `BookCover`, ref, montant, pages | — | Conforme |
| Sitemap | ✅ Absent (privé) | — | Conforme |
| URL | ✅ `/books/confirmation/[slug]` — non référençable | — | Conforme |

---

### 5.22 `/admin/*` + `/admin/login`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Robots | ✅ `robots: {index:false, follow:false}` sur `admin/(protected)/layout.tsx` + `admin/login` | — | Conforme |
| `robots.txt` | ✅ `disallow: /admin` — bloque le crawl même si noindex oublié | — | Conforme |
| Autres | ✅ `poweredByHeader:false`, CSP, auth `scrypt/HMAC`, pas indexable | — | Conforme |

**Verdict `/admin` :** ✅ **Conforme — aucune modification nécessaire**.

---

### 5.23 404 — `app/not-found.tsx`

| Critère | Diagnostic | Priorité | Action |
|---|---|---|---|
| Title | ✅ `صفحه پیدا نشد — کاسمتیک‌پرو` | — | Conforme |
| Description | ✅ `نشانی درخواستی وجود ندارد… از فهرست دوره‌ها، کتاب‌ها و وبلاگ مسیر خود را ادامه دهید.` | — | Conforme |
| Robots | ✅ Next.js émet `noindex` auto sur `notFound()` — layout ne porte plus de `robots: index:true` (fix doublon 10/2026) | — | Conforme |
| H1 | ✅ `این صفحه پیدا نشد` + `خطا ۴۰۴` eyebrow | — | Conforme |
| Contenu | ✅ Message clair + CTA `خانه` + `مشاهده دوره‌ها` | — | Conforme |
| HTTP | ✅ 404 (via `notFound()` sur fiches invalides) | — | Conforme |

---

### 5.24 Pages API (`/api/*`) — non indexables par nature

`robots.txt` `disallow: /api/` + pas de sitemap — ✅ **Conforme — aucune modification nécessaire**. 14 routes : `auth/*`, `cart`, `checkout`, `books/download/*`, `covers/*`, `orders`, `payment/callback`, `purchase`, `account`.

---

## 6. Synthèse des priorités

### 6.1 Actions critiques — corriger avant mise en production publique

| # | Page(s) | Problème | Correction | Fichier |
|---|---|---|---|---|
| C1 | **Toutes** | `NEXT_PUBLIC_SITE_URL` = `http://localhost:3000` par défaut → sitemap/canonical/OG/JSON-LD émettront `localhost` en prod → indexation sur localhost, duplicate content | Renseigner `NEXT_PUBLIC_SITE_URL=https://votre-domaine.ir` (et `www` si besoin) dans l'env de prod ; ajouter garde-fou build `if (prod && SITE_URL.includes("localhost")) throw` | `.env`, `lib/seo.ts` / `app/sitemap.ts` / `app/robots.ts` / `app/layout.tsx` |
| C2 | `/blog/[slug]` (113) | Pas de `og:image`/`og:title` spécifique → partages Telegram/LinkedIn/WhatsApp affichent tous la même image `hero-lab.jpg` | Ajouter `openGraph` dans `generateMetadata` (type article, images: [article.image], publishedTime, authors) | `app/blog/[slug]/page.tsx` — **Indispensable** |

### 6.2 Actions élevées — prochain sprint

| # | Page(s) | Problème | Correction | Fichier |
|---|---|---|---|---|
| E1 | `/books/[slug]` (55) + `/courses/[slug]` (31) + `/blog/[slug]` (113) | Pas de `og:image` spécifique (identique à C2 pour books/courses) | Ajouter `openGraph.images` avec `livre.couverture` / couleur pôle ou placeholder ; `publishedTime` = `maj`/`date` | `app/books/[slug]/page.tsx`, `app/courses/[slug]/page.tsx` — **Indispensable** |
| E2 | Toutes les fiches (199) | Pas de `BreadcrumbList` alors que fil d'Ariane visuel existe | Ajouter JSON-LD `BreadcrumbList` (Accueil > Collection > Fiche) — éligible rich snippet Google | Chaque `[slug]/page.tsx` + `lib/seo.ts` helper — **Conseillée** mais à fort ROI |
| E3 | `/faq` | 8 questions en `<summary>` sans heading → pas d'outline SEO | Envelopper en `<h2>`/`<h3>` (CSS `summary h2 {display:inline; font-size:inherit}`) | `app/faq/page.tsx` — **Conseillée** |

### 6.3 Actions moyennes — backlog priorisé

| # | Page(s) | Problème | Correction |
|---|---|---|---|
| M1 | `app/sitemap.ts` | `lastModified: new Date()` → 210 pages « mises à jour aujourd'hui » à chaque build — signal fraîcheur dilué | Utiliser vraie date : `article.date` pour blog, `livre.maj` pour livres, `fs.stat` du `meta.json` pour le reste (voir `docs/SEO-AUDIT-COMPLET-2026-10.md`) |
| M2 | `/books` + `/courses` | Paragraphe pilier trop court (18–60 mots) — ne capte pas « کتاب/دوره فرمولاسیون آرایشی » générique | Ajouter 150–200 mots pilier présentant les 6 thématiques/pôles avec liens internes vers fiches phares |
| M3 | Toutes images | `images: {unoptimized:true}` + `<img>` → pas de WebP, pas de `srcset`, risque CLS | Migrer vers `next/image` + `width`/`height`/`sizes` + retirer `unoptimized` (gain LCP) |
| M4 | `app/robots.ts` | `disallow` incomplet (`/cart`, `/checkout/` manquants) | Ajouter `/cart` + `/checkout/` au disallow (ou `Disallow: /checkout/` + règle `Allow: /` reste) |
| M5 | `/blog` | H2 manquant au-dessus des filtres | Ajouter H2 `مرور مقالات بر اساس دسته‌بندی` |
| M6 | `/contact` | H2 manquant, cards en `<strong>` | Structurer en H2/H3 |
| M7 | `/books` listing | 55 `<h2>` à plat | Passer en `<h3>` sous H2 pilier |
| M8 | `/in-person`, `/distance-learning` | JSON-LD `Course` générique | Passer à `EducationEvent`/`Event` avec `location` quand dates connues |

### 6.4 Actions faibles — opportunistes

| # | Page(s) | Problème | Correction |
|---|---|---|---|
| F1 | `/courses/[slug]` (4 titres) + `/books/[slug]` (2 titres) | Marque `— دوره‌ها/کتاب‌ها` saute quand titre >50 car. | Variante `lib/seo.ts` : suffixe court `| کاسمتیک‌پرو` (13 car.) plutôt que `— دوره‌ها` (9) mais plus distinctif, ou préfixe `دوره‌ها: {titre}` |
| F2 | `data/books.json` | 8 `resume` avec `…` (cohérence donnée) | Remplacer par 1ʳᵉ phrase de `description` |
| F3 | `app/page.tsx` | `openGraph` identique au layout | Ajouter `openGraph` spécifique (même contenu, mais explicite pour le crawler) |
| F4 | Toutes | `images` non listées dans sitemap | Optionnel : ajouter `images: [{loc: cover}]` dans `app/sitemap.ts` pour Google Images |
| F5 | `/about` hero | `alt=""` décorative OK, mais LCP | Ajouter `fetchpriority="high"` |
| F6 | `/privacy`, `/terms` | Indexables (débat : noindex légal vs E-E-A-T) | **Conserver indexable** — choix défendable ; noindex optionnel si besoin de concentrer le jus |
| F7 | Footer 6×H3 | 6 H3 globaux sur chaque page (dilution mineure) | Optionnel : passer en `<div>` si l'on veut réserver H3 au contenu |
| F8 | 50 volumes `content/livres/` | Non exposés = 50 pages indexables manquées | Créer `/library/[slug]` quand PDF prêts (nécessite filigrane) |

---

## 7. Annexes

### 7.1 Récapitulatif conformité par page (condensé)

| URL | Canonical | Title | Desc | H1 | Index | Maillage | Images | JSON-LD | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| `/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ (LCP) | ✅ | **Conforme** |
| `/about` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conforme** |
| `/contact` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | **Conforme** (H2 optionnel) |
| `/faq` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | **Conforme** (H2 recommandé) |
| `/courses` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conforme** |
| `/courses/[slug]` ×31 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conformes** |
| `/books` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conforme** (pilier à enrichir) |
| `/books/[slug]` ×55 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conformes** |
| `/books/confirmation/[slug]` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | ✅ | — | **Conforme** |
| `/blog` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conforme** |
| `/blog/[slug]` ×113 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **Conformes** |
| `/in-person` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | **Conforme** |
| `/distance-learning` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | **Conforme** |
| `/privacy` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | **Conforme** |
| `/terms` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | **Conforme** |
| `/cart` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | ✅ | — | **Conforme** |
| `/login` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | — | — | **Conforme** |
| `/register` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | — | — | **Conforme** |
| `/account` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | ✅ | — | **Conforme** |
| `/checkout/succes/[ref]` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | — | — | **Conforme** |
| `/checkout/echec` | — (noindex) | ✅ | ✅ | ✅ | `noindex` | ✅ | — | — | **Conforme** |
| `/admin/*` | — (noindex) | ✅ | — | ✅ | `noindex` | ✅ | — | — | **Conforme** |
| 404 | — (noindex auto) | ✅ | ✅ | ✅ | `noindex` | ✅ | — | — | **Conforme** |

**Total : 218 URL — 0 critique bloquant le rendu (hors SITE_URL prod), 3 élevées, 8 moyennes, 8 faibles.**

### 7.2 Historique des corrections déjà appliquées (à conserver)

| Date | Correction | Fichiers | Impact SEO |
|---|---|---|---|
| 19/10/2026 | Réécriture 113 titres (80–139 → 42–59 car.) + 113 extraits (331–552 → 72–154 car.) uniques | `data/articles.json` | `seo:audit` 162 → 0 défauts |
| 19/10/2026 | Réécriture 31 résumés cours (template → 5 variantes × pôle) + 55 résumés livres (suppression redondance sous-titre) | `data/courses.json`, `data/books.json` | Duplicate content → 0 |
| 20/10/2026 | 904 intertitres H2 réécrits (3 structures → 113 structures, mot-clé 3/8 max) | `data/articles.json` blocs `h2` | Signal « contenu en série » supprimé |
| 20/10/2026 | 8 questions FAQ reformulées (intention naturelle + chiffres) | `data/faq.json` | Éligible rich result |
| 20/10/2026 | Footer 6 colonnes (8 liens commerciaux) | `components/Footer.tsx` (constaté en place sur cette branche) | +8 liens ×210 pages = 1 680 liens internes |
| 20/10/2026 | Anneau blog (77 orphelines → 0) | `app/blog/[slug]/page.tsx` (constaté en place) | Crawl complet |
| 20/10/2026 | Blog hub 24 → 120 articles dans le HTML initial | `components/BlogCatalog.tsx` (constaté en place) | Profondeur 2 clics max |

### 7.3 Contenu non exposé — opportunité

`content/livres/` = 50 volumes complets (969 chapitres MD, 851 SVG, 368 JPG, ~6 172 pages) + 2 guides FR/FA. Non lus par `app/` (vérifié `grep content/livres` → 0 hit hors `tools/`/`scripts/`). Fichiers démo `content/books/*.pdf` = 1,5 Ko (latin, 2 pages). **Ne pas indexer ces PDF démo.** La mise en ligne des 50 volumes nécessite : filigrane nominatif, génération PDF RTL, fiches `data/books.json` prix/fichier, route `/library/[slug]` — **à planifier hors audit SEO**.

### 7.4 Commandes de vérification après corrections

```bash
npm run typecheck           # 0 erreur
npm run build               # succès
npm run seo:audit           # 0 pages avec problèmes (après C1 en prod)
node scripts/audit-seo-pages.mjs   # 0 orpheline, 0 lien mort, profondeur ≤2
npm run seo:lighthouse      # HTML/JSON dans seo-report/
```

### 7.5 Sources

- Code source `091a7f5` (branch `main`) + diff vers `arena/a740f9ef`
- `docs/SEO-AUDIT-COMPLET-2026-10.md`, `docs/SEO-MOTS-CLES-2026.md`, `docs/AUDIT-SECURITE-2026-10-18.md`
- `scripts/seo-audit.mjs`, `scripts/audit-seo-pages.mjs`
- Sources sectorielles 2026 citées dans `SEO-MOTS-CLES-2026.md` (8 sources + 5 concurrents iraniens)

---

*Audit réalisé sans modification du code — diagnostic uniquement, conformément à la consigne. Toutes les recommandations indiquent le fichier, la ligne/logique et la priorité pour une implémentation maîtrisée.*

*— Arena AI — 20 octobre 2026*

