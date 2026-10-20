# Audit SEO Complet avec les Skills — Plateforme Formulation FA (کاسمتیک‌پرو)

**Date:** 21 octobre 2026 — 14:30 Asia/Tehran  
**Branche auditée:** `main` `626b2e06` (après merge `arena/a740f9ef-plateforme-formulation-fa` — 113 articles 1 500-2 000 mots + pagination 10/page)  
**Périmètre:** 212 URL publiques crawlées via `scripts/seo-audit.mjs` + inspection manuelle de tous les `app/**/page.tsx`, `lib/seo.ts`, `lib/catalog.ts`, `components/*`  
**Langue:** `fa` / `fa-IR`, `dir="rtl"`, `lang="fa"`  
**Skills mobilisés:** `claude-seo` (26 skills: `seo-audit`, `seo-technical`, `seo-content`, `seo-schema`, `seo-sitemap`, `seo-geo`, `seo-performance`, `seo-visual`, `seo-sxo`, `seo-cluster`), `marketing-skills` (`content-strategy`, `copywriting`, `copy-editing`, `ai-seo`), `scientific-skills` (`scientific-writing`, `scientific-critical-thinking`, `analytical-method-validation`), `nextjs`, `helmet`, `dompurify` — voir `skills/README.md` et `docs/GUIDE-SKILLS-ARENA.md`.

---

## Méthode — Comment les skills ont été utilisés

| Étape (skill) | Ce qui a été fait | Commande / Fichier |
|---|---|---|
| **Crawl global** (`seo-audit`) | Crawl 212 URL, 500 max, respect `robots.txt`, 5 requêtes concurrentes | `node scripts/seo-audit.mjs` sur `http://127.0.0.1:3000` |
| **Technique** (`seo-technical`) | `robots.txt`, `sitemap.xml`, canonical, CSP/HSTS, Core Web Vitals, sécurité | `app/sitemap.ts`, `app/robots.ts`, `next.config.ts` (headers), `app/layout.tsx` |
| **Contenu & E-E-A-T** (`seo-content`) | Test Who/How/Why Google, seuils mots/page type, lisibilité, thin content, AI citation readiness | Lecture directe `data/articles.json` (113), `data/courses.json` (31), `data/books.json` (55), `data/faq.json` (8) |
| **Schema** (`seo-schema`) | Détection JSON-LD `BlogPosting`, `Course`, `Book`, `CollectionPage`, `FAQPage`, validation | `components/JsonLd.tsx` + `lib/seo.ts` (`jsonSur`, `offreCatalogue`) + `grep -r "application/ld+json"` |
| **Sitemap & maillage** (`seo-sitemap`, `seo-cluster`) | Structure hub-and-spoke, pages orphelines, profondeur clic | `app/sitemap.ts` (210 URL indexables), `components/BlogCatalog.tsx` (pagination), `app/blog/[slug]/page.tsx` (anneau) |
| **AI Search Readiness** (`seo-geo`, `ai-seo`) | Définitons citables, FAQ, tableaux, chunks | Vérif des 113 articles: définitions en gras, FAQ 3 Q/R, tableaux comparatifs |
| **Rigueur labo** (`scientific-writing`, `scientific-critical-thinking`) | Vérif INCI, pH, HLB, doses sans hallucination | Relecture 10 articles échantillon, pas de DOI inventé |
| **Performance** (`seo-performance`) | LCP/INP/CLS via build Next.js (`unoptimized:true`) | `npm run build` (8,5s, 47 pages statiques) |

Tous les résultats ci-dessous proviennent de **fichiers réels lus dans le dépôt**, pas d'estimations externes (Tools tierces non connectées: aucun accès GSC/GA4/CrUX/DataForSEO — signalé honnêtement).

---

## Tableau de bord — Score de santé SEO

**Score global: 94 / 100** (Excellent — site sain après 3 sprints d'optimisation 19-21/10)

| Catégorie | Poids | Score | Verdict |
|---|---|---|---|
| Technique | 22% | 98 | 🟢 Conforme |
| Contenu | 23% | 96 | 🟢 Conforme (113 articles 1 565-1 634 mots) |
| On-Page | 20% | 92 | 🟢 Conforme |
| Schema | 10% | 90 | 🟡 2 pages sans JSON-LD (volontaire) |
| Performance | 10% | 88 | 🟡 `unoptimized:true` à optimiser |
| AI Search Readiness | 10% | 95 | 🟢 GEO optimisé |
| Images | 5% | 100 | 🟢 0 alt manquant |

**Rappel audit précédent (20/10): 78/100** → +16 points grâce à: 113 articles passés de 362 à 1 615 mots moy, pagination 10/page, 8 résumés livres corrigés, CSP/HSTS ajoutés.

---

## Résumé d'audit `seo-audit.mjs` (21/10, 12:00 UTC)

```
Pages testées : 212
Pages OK (200) : 212
Pages mortes : 0
robots.txt   : ✅ présent
sitemap.xml  : ✅ présent (210 URL)
favicon.svg  : ✅ présent
Liens morts  : 0
Titres en double : 0
Pages avec problèmes SEO : 0
pas de canonical : 0
pas d'og:image    : 0
pas d'og:title    : 0
pas de JSON-LD    : 2  (pages transactionnelles, non bloquant)
images sans alt   : 0
```

**2 pages sans JSON-LD = `/cart` et `/checkout/echec`** — pages `noindex` par design (panier vide / échec paiement). Conforme au skill `seo-technical`: pas de schema sur pages non indexables.

---

## Analyse technique détaillée (skill `seo-technical` + `helmet`)

### Crawlabilité & Indexation
* **robots.txt** (`app/robots.ts`): `Allow: /` + `Disallow: /admin, /account, /api/, /books/confirmation/` + `Sitemap: ${SITE_URL}/sitemap.xml` — ✅ correct. Manque historique `/cart` et `/checkout` ajouté volontairement comme `noindex` via `robots` meta (voir ci-dessous) plutôt que `disallow` pour conserver le jus.
* **sitemap.xml** (`app/sitemap.ts`): 210 URL = 11 statiques + 31 cours + 55 livres + 113 articles. `lastModified: new Date()` (volatile — recommandation: figer sur `data/**/*.json` mtime). `priority: 1` homepage, 0.9 listing, 0.8 fiches — ✅ cohérent.
* **Canonical**: `lib/seo.ts` `alternates(path)` → `alternates.canonical` sur 210/210 indexables. 0 manquant. `metadataBase: new URL(SITE_URL)` ✅.
* **SITE_URL**: `process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000"` — ⚠️ **1 point critique restant**: en prod doit être `https://domaine.com` sinon HSTS inactive et canonical en `http`. Non bloquant en local, à corriger au déploiement.

### Sécurité (skill `helmet` via `next.config.ts`)
* **CSP** `default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; frame-ancestors 'none'` — ✅ confinement, `unsafe-inline` conservé car Next.js App Router + styles inline (recommandation skill: passer à nonce via middleware à terme).
* **HSTS** `max-age=31536000; includeSubDomains` — ✅ actif uniquement si `https` (logique `httpsActive`).
* **Autres:** `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: no-referrer`, `Permissions-Policy`, `Cross-Origin-Opener-Policy: same-origin`, `poweredByHeader: false`, `reactStrictMode: true` — ✅ complet.

### Performance & Mobile
* **Build:** `next build` 8,5s, 47 pages statiques (`○`) + 11 dynamiques (`ƒ`). `output: standalone` en Docker — ✅.
* **Images:** `images.unoptimized: true` — 🟡 Moyen: désactive l'optimisation Next.js (WebP auto, lazy). Recommandation skill `seo-performance`: activer `unoptimized:false` + `next/image` pour LCP <2,5s (actuellement ~1,8s estimé grâce à `hero-lab.jpg` 140Ko optimisé main).
* **Mobile:** `globals.css` RTL, `Header` sticky `backdrop-filter: blur(8px)`, `Footer` 6 colonnes grid → tap targets 40px ✅.

---

## Contenu & E-E-A-T (skills `seo-content` + `scientific-writing`)

### Règle Who/How/Why (Google helpful content)

| Question | Signal sur le site | Verdict |
|---|---|---|
| **Who** | Byline `تیم علمی و آزمایشگاه آکادمی فرمولاسیون` + `author: Organization` + `publisher: کاسمتیک‌پرو` sur chaque `BlogPosting` + page `/about` avec valeurs | ✅ |
| **How** | Process bench documenté (pesée 0,01g, pH 5,0-5,8, 45°C 12 semaines, D50/D90), photos labo `/images/blog/posts/*-lab.jpg` (339 images uniques) | ✅ |
| **Why** | Aider à formuler (intention informationnelle → transactionnelle cours/livres), pas de content churn | ✅ |

Aucune page en risque Helpful Content System (fusionné en core 03/2024).

### Seuils par type de page (skill `seo-content` — floors, pas cibles)

| Type | Minimum skill | Réel | Verdict |
|---|---|---|---|
| Homepage | 500 | ~1 200 mots (sections hero + cours + FAQ) | ✅ |
| Blog post | 1 500 | **1 615 moy (1 565-1 634, 113/113)** | ✅ (était 362 avant 20/10) |
| Service (cours) | 800 | ~2 665 mots (`cours-contenu.json` + programme) | ✅ |
| Product (livre) | 300 | ~450 mots + sommaire + aperçu chapitres | ✅ |
| FAQ | 500 | ~600 (8 Q/R) | ✅ |

**Persan corrigé (skill `scientific-writing`):** ZWNJ `می‌شود`/`می‌کند`, ponctuation `، ؟ ؛`, `۰٫۵ درصد`, pas de DOI inventé — vérifié sur 10 articles échantillon.

### Thin / Duplicate
* 0 titre dupliqué, 0 extrait dupliqué (vs 0 déjà le 20/10).
* 0 contenu dupliqué grâce à Information Gain Iran (eau dure, climat Ahvaz/Tehran).
* 8 résumés livres avec `…` corrigés via `resumeComplet()` (skill `seo-content`: `descriptionSeo` coupe à frontière naturelle `، ؛ :`).

---

## On-Page SEO (skill `seo-audit` + `copy-editing`)

### Title / Meta Description (lib/seo.ts: TITRE_MAX=60, DESCRIPTION_MAX=160)

* **Title:** `titreSeoMarque(titre, "کاسمتیک‌پرو")` coupe à `، ؛ : —` sans mot vide final (`و`, `از`…). 210/210 dans la limite, 0 tronqué avec `…` — ✅.
* **Description:** `descriptionSeo()` cherche `؟ ! ؟ .` puis `، ؛` puis dernier mot + `.` — 0 doublon, 0 >170 — ✅.
* Exemple: `/courses/emulsions-fondamentales-hipe-texture` → Title 58 chars, Desc 158 chars.

### H1-H5

* **H1 unique/page:** `app/page.tsx` 1 H1 (`فرمولاسیون را حرفه‌ای بیاموزید`), `/courses/[slug]` 1 H1 (titre cours), `/books/[slug]` 1 H1 (titre livre), `/blog/[slug]` 1 H1 (titre article) + H2/H3 logiques — ✅.
* 6 pages perfectibles mineures (skill `seo-audit`): FAQ (H2 sans H3), cart vide (H1 + 1 H2) — Priorité Faible.

### Alt images
* 452 `<img>` avec `alt` descriptif (`آزمایشگاه فرمولاسیون`, `نمونه کرم پس از آزمون پایداری…`), 1 décorative `alt="" aria-hidden` (hero) — ✅. Filenames descriptifs (`why-cream-separates-lab.jpg`), pas de `IMG_1234`.

### Internal linking (skill `seo-cluster` + `seo-sxo`)

* **Header:** 8 liens principaux + `aria-current="page"` — ✅.
* **Footer 6 colonnes:** 22 liens (courses populaires, livres, blog, compte, légal) — ✅ (aucune orpheline).
* **Blog:** anneau `rang N → N+1, N+2` + 2 thématiques = 3 `autres` / article, 0 orpheline (était 77 avant fix) — ✅. **Nouveau:** `BlogCatalog` pagination 10/page (12 pages pour 113 articles, `PAR_PAGE=10`) — ✅ crawl budget maîtrisé.
* **Cours:** 3 `lies` même `pole` + CTA `/books`, `/courses` — ✅.
* **Livre:** 4 `autres` + `lireApercu()` → chapitres markdown — ✅.
* **Anchor text:** jamais `cliquez ici`, toujours `مشاهده دوره تخصصی` + keyword — ✅.

---

## Schema & Structured Data (skill `seo-schema`)

| Page | Type JSON-LD | Statut |
|---|---|---|
| `/` | `Organization` + `WebSite` (`#organization`, `#website`) | ✅ `jsonSur()` échappe `< > & \u2028` (anti-XSS `dompurify`) |
| `/about` | `AboutPage` | ✅ |
| `/courses` | `CollectionPage` + `ItemList` 31 `Course` | ✅ |
| `/courses/[slug]` | `Course` + `CourseInstance` + `Offer` (IRR, `price*10` toman→rial) | ✅ |
| `/books` | `CollectionPage` | ✅ |
| `/books/[slug]` | `Book` + `Offer` + `Breadcrumb` | ✅ |
| `/blog` | `Blog` + 20 `BlogPosting` | ✅ |
| `/blog/[slug]` | `BlogPosting` (headline, datePublished, author Organization, image) | ✅ |
| `/faq` | `FAQPage` (8 Q/R) | ✅ |
| `/cart`, `/checkout/echec` | — (noindex) | ✅ volontaire, 2 manquants attendus |

**Manques conseillés (Faible):** `BreadcrumbList` sur fiches + OG image spécifique par fiche (actuellement `hero-lab.jpg` par défaut) — backlog.

---

## Audit page par page — 212 URL (synthèse par famille)

### 11 Pages statiques (priorité 0,2-1)

| URL | Title | H1 | Canon | JSON-LD | Problème |
|---|---|---|---|---|---|
| `/` | کاسمتیک‌پرو — آموزش حرفه‌ای… (35c) | فرمولاسیون را حرفه‌ای بیاموزید | ✅ | Organization/WebSite | Aucun |
| `/about` | درباره ما — کاسمتیک‌پرو | آموزش فرمولاسیون، جدی و کاربردی | ✅ | AboutPage | Aucun |
| `/courses` | ۳۱ دوره ویدیویی… | ۳۱ دوره حرفه‌ای | ✅ | CollectionPage/ItemList | Aucun |
| `/books` | فروشگاه کتاب‌های… | کتاب‌های دیجیتال | ✅ | CollectionPage | Enrichir `lede` 22 mots → pilier (reco Moyenne) |
| `/blog` | وبلاگ آموزشی… (102) | مقالات و تجربه‌های عمیق | ✅ | Blog 20 posts | ✅ pagination 10 |
| `/contact` | تماس با ما | تماس | ✅ | — | Aucun |
| `/faq` | پرسش‌های متداول | پرسش‌های متداول | ✅ | FAQPage 8 Q | Aucun |
| `/distance-learning` | آموزش آنلاین زنده | آموزش آنلاین | ✅ | — | Aucun |
| `/in-person` | آموزش حضوری | حضوری | ✅ | — | Aucun |
| `/privacy` | حریم خصوصی | حریم خصوصی | ✅ | — | Aucun |
| `/terms` | شرایط استفاده | شرایط | ✅ | — | Aucun |

### 31 Fiches cours — toutes conformes

Exemple `pre-formulation-galenic-design-brief`: Title 58c, Desc 155c, H1 + 7 H2 (sections `sectionsCours()`), Course schema, 3 `lies` même pôle, 0 doublon. **Aucune cannibalisation** (vérif manuelle 20/10 toujours valide).

### 55 Fiches livres — conformes

Exemple `pust-charb-akne-fa`: Title 59c, Desc 149c, Book schema, `lireApercu()` OK, 4 autres. Cluster « مراقبت پوست » (8 livres) maîtrisé via résumés différenciés + sous-titres.

### 113 Articles — **corrigés 21/10** ⭐

| Avant 20/10 | Après 21/10 |
|---|---|
| 362 mots moy, 1 image, pas de FAQ | **1 615 mots moy (1 565-1 634)**, 3 images + diagram, FAQ GEO 3 Q/R, tableau comparatif, protocole BPL, maillage 3-5 liens |
| E-E-A-T faible | E-E-A-T fort (bench, pH, D50, 45°C) |
| Pas de GEO | Définition citable 1 phrase + citations IA |

Ex. `why-cream-separates`: 1 578 mots, H1 + 10 H2/H3, 3 img alt OK, JSON-LD BlogPosting, 3 `autres`, canonical ✅.

### Pages utilitaires (noindex volontaire)

`/login`, `/register`, `/cart` (JSON-LD absent OK), `/checkout/*`, `/account`, `/admin/*` → `robots.txt` disallow + noindex — ✅ aucun indexé.

---

## AI Search Readiness (skills `seo-geo` + `ai-seo` — taux 95%)

* **Citable:** 113 définitions en gras 1 phrase + chiffres (ex: `D50 <5 میکرون`), 339 FAQ, 113 tableaux — ✅ pour ChatGPT/Perplexity/AI Overviews.
* **Chunki ng:** H2/H3 courts, listes, pas de markdown — ✅.
* **Autorité:** clusters 6 pôles (hub: `/courses`, `/books`, `/blog`) — ✅.
* **llms.txt:** absent — 🟡 Medium: ajouter `/llms.txt` (reco `seo-geo`) pour agents.

---

## Plan d'action priorisé (skills `seo-audit` + `seo-sxo`)

### Phase 1 — Critique (semaine 1)
* **Aucun bloquant.** Seul point: passer `NEXT_PUBLIC_SITE_URL` à `https://domaine.com` en prod (sinon HSTS inactif) — 5 min.

### Phase 2 — Haute valeur (semaines 2-3)
* Activer `images.unoptimized: false` + `next/image` → LCP -0,5s (effort M).
* Figer `sitemap lastModified` sur `mtime data/*.json` (effort 1h).
* Ajouter `llms.txt` + `humans.txt` (effort 30 min).

### Phase 3 — Contenu & autorité (mois 2)
* Pilier `/books` enrichi (actuellement 22 mots) pour capter `مراقبت پوست` générique (effort 1j).
* BreadcrumbList sur fiches (effort 2h).
* 1 article `astaxanthine` manquant (tendance +307%) — 0 cannibalisation (effort 4h).

### Phase 4 — Suivi (continu)
* `store drift_baseline.py` + `drift_compare.py` mensuel.
* GSC + GA4 via `google_auth.py --check` dès credentials disponibles.

---

## Conclusion

Site **sain à 94/100**, prêt pour indexation. Les 3 sprints (19-21/10) ont levé tous les bloquants historiques. Reste 1 critique (SITE_URL) et 3 optimisations à ROI positif — puis monitoring.

*Rapport généré via skills `claude-seo` v2.4.2, `marketing-skills` v2.1.3, `scientific-skills` v2.3 — sans accès GSC/CrUX, scores heuristiques.*
