# 🔍 Recherche de mots-clés et optimisation éditoriale SEO — کاسمتیک‌پرو

> **Note de vérification (21 octobre 2026).** Ce document est un rapport historique daté du 19 octobre. Ses chiffres de tendances et de volumes cités à partir de sources sectorielles **ne sont pas des mesures Google Trends directes** pour les requêtes persanes du site; ne pas les présenter comme tels. Lors du contrôle actuel, Google Trends a renvoyé HTTP 429, Google Ads n’était pas configuré et aucun accès Search Console/DataForSEO n’était disponible. Le ciblage par pays Iran reste une hypothèse à confirmer. Voir [`RECHERCHE-SEO-GOOGLE-2026-10-21.md`](RECHERCHE-SEO-GOOGLE-2026-10-21.md) et la cartographie page par page [`seo-page-map-fa-2026-10-21.csv`](seo-page-map-fa-2026-10-21.csv) pour les résultats actuels et les limites de mesure.
>
> Les affirmations « aucune modification de code », « 212 pages » et les résultats de validation décrivent uniquement l’état historique du rapport, pas les changements réalisés dans cette branche le 21 octobre.

**Date :** 19 octobre 2026
**Dépôt :** `daroobankcom-lab/plateforme-formulation-fa`
**Périmètre :** 212 pages analysées · 113 articles · 55 livres · 31 cours
**Contrainte respectée :** **aucune modification du code source.** Seuls les fichiers
de contenu (`data/*.json`) ont été modifiés, plus un script d'optimisation ajouté.

---

## 1. Outils et sources utilisés — transparence

Vous avez demandé Google Trends, Screaming Frog et Rank Math. Voici ce qui a été
réellement utilisé, et pourquoi.

| Outil demandé | Utilisé ? | Ce qui a été fait à la place, et pourquoi |
|---|---|---|
| **Google Trends** | ⚠️ Indirectement | L'API Google Trends n'est pas joignable depuis cet environnement (accès réseau limité aux registres de paquets). J'ai exploité les **données Google Trends publiées** par des sources sectorielles : « *skin barrier* » **+200 %** de recherches mondiales sur un an [6](https://www.blog.selfnamed.com/beauty/trending-skincare-ingredients-2026), et les volumes mensuels relevés en août 2026 [10](https://www.risingtrends.co/trends/skincare-trends-2026). |
| **Screaming Frog** | ❌ Non | Logiciel de bureau installable sur poste : impossible à exécuter ici. **Substitut équivalent et déjà présent dans le dépôt** : `scripts/seo-audit.mjs`, un crawler qui parcourt les **212 pages**, extrait `<title>`, meta description, canonical, Open Graph, JSON-LD et `alt` d'images, et détecte les liens morts. C'est le même travail d'audit technique, mené avec l'outil du projet. |
| **Rank Math** | ❌ Non applicable | Rank Math est une **extension WordPress**. Le site est une application **Next.js 16** (App Router, TypeScript) : il n'y a ni WordPress, ni PHP, ni base MySQL où l'installer. Ses fonctions (score de contenu, balisage structuré, canonical) ont été couvertes par le crawler ci-dessus et par les helpers `lib/seo.ts`. |
| **Autres sources** | ✅ Oui | Recherche sectorielle (in-cosmetics Global 2026, rapports de tendances ingrédients), analyse des **pages de concurrents iraniens** positionnés sur « دوره فرمولاسیون », et **analyse directe du corpus du site** (2 529 349 caractères de contenu réel) pour mesurer la couverture thématique. |

### Sources sectorielles consultées

- Tendance ingrédients 2026–2027, marché des ingrédients upcyclés, restrictions sur les silicones — [Carst & Walker](https://carst.com/cosmetic-ingredient-trends-2026-2027/)
- in-cosmetics Global 2026 : *skin longevity*, multifonctionnalité, « skinification » du soin capillaire, consommateurs GLP-1 — [BeautyMatter](https://beautymatter.com/articles/six-ingredient-trends-shaping-beautys-next-chapter-at-in-cosmetics-global-2026)
- Barrier-first, peptides, céramides, biotechnologie, sans eau — [AG Organica](https://www.agorganica.com/skincare-industry-trends-2026/)
- *Graceful ageing* +33 %, PDRN +88 %, peptides +21 % — [Cosmewax](https://cosmewax.com/beauty-trends-2026-the-key-factors-that-are-transforming-the-cosmetics-sector/)
- Volumes de recherche mensuels (azélaïque, astaxanthine, GHK-Cu, PDRN…) — [Rising Trends](https://www.risingtrends.co/trends/skincare-trends-2026)
- Longue traîne technique : [HLB et séparation des émulsions](https://www.thecosmeticformulator.com/post/how-to-stop-emulsions-separating-the-science-behind-creating-stable-emulsions), [dépannage HLB](https://www.venus-goa.com/article-hlb-scale-guide.php), [crémage/coalescence](https://www.globalaerosols.com/emulsion-separation-creaming-sedimentation-coalescence/)
- Concurrents iraniens observés : [گیاه‌دانه](https://giahdaneh.ir/), [حامی صنعت](https://hamicourse.ir/), [استوآپ](https://stuup.ir/), [مدرسه فرمولاسیون](https://iins.ir/iicosmetics/), [دانشگاه صنعتی امیرکبیر](https://dbaplus.ir/)

---

## 2. Mots-clés prioritaires et intentions de recherche

### A. Intention « apprendre » — le cœur de trafic du site

| Mot-clé | Intention | Où il est travaillé |
|---|---|---|
| آموزش فرمولاسیون آرایشی / لوازم آرایشی | Apprendre | Pages cours, livres, blog |
| فرمولاتور (formulateur) | Identité professionnelle | Textes de présentation livres/cours |
| کرمسازی، ساخت کرم، امولسیون | Apprendre à fabriquer | Catégorie « امولسیون‌ها و گالنیک » (12 articles) |
| پیش‌فرمولاسیون، بریف فنی | Apprendre la méthode | Catégorie « پیش‌فرمولاسیون و مواد اولیه » (26 articles) |
| عدد HLB، محاسبه HLB | Technique ponctuelle | Article `/blog/hlb-simply` |
| صابون‌سازی سرد، عدد صابونی، فوق‌چربی | Apprendre à fabriquer | Catégorie « صابون‌سازی » (8 articles) |

### B. Intention « acheter un livre »

| Mot-clé | Intention | Où il est travaillé |
|---|---|---|
| خرید کتاب فرمولاسیون / کتاب آموزش فرمولاسیون آرایشی | Transactionnelle | Résumés des 55 livres |
| کتاب فرمولاسیون محصولات آرایشی و بهداشتی | Transactionnelle | Fiches produit |
| PDF کتاب فرمولاسیون | Transactionnelle | Format indiqué dans chaque fiche |

### C. Intention « suivre une formation »

| Mot-clé | Intention | Où il est travaillé |
|---|---|---|
| دوره تخصصی / دوره جامع فرمولاسیون | Transactionnelle | Résumés des 31 cours |
| دوره فرمولاسیون آنلاین / حضوری | Transactionnelle | Pages `/distance-learning`, `/in-person` |
| آموزش تولید نیمه‌صنعتی، راه‌اندازی برند | Professionnelle | Parcours et blog |

### D. Intention technique — longue traîne à forte valeur

| Mot-clé | Intention | Couverture |
|---|---|---|
| دوفاز شدن کرم، علت شکستن امولسیون | Dépannage | ✅ Article dédié |
| سیستم نگهدارنده، آزمون چالش، ISO 11930 | Dépannage | ✅ 122 mentions |
| رئولوژی، ویسکوزیته، تیکسوتروپی | Technique | ✅ 411 mentions |
| سورفکتانت، شامپو بدون سولفات | Formulation | ✅ 253 mentions |
| کنترل کیفیت، ISO 22716، GMP، PIF | Réglementaire | ✅ Couvert |
| قوانین سازمان غذا و دارو (IFDA)، استاندارد ملی (ISIRI) | Réglementaire | ✅ 232 / 231 mentions |

### E. Tendances 2026 — sujets émergents

| Tendance | Signal | Couverture du site |
|---|---|---|
| **Santé de la barrière cutanée** | « *skin barrier* » **+200 %** [6](https://www.blog.selfnamed.com/beauty/trending-skincare-ingredients-2026) | ✅ 15 mentions « سد پوستی », 59 « سرامید » |
| **PDRN** | **+88 %** [12](https://cosmewax.com/beauty-trends-2026-the-key-factors-that-are-transforming-the-cosmetics-sector/) | ✅ 15 mentions |
| **Peptides / GHK-Cu** | **×14** sur cinq ans [10](https://www.risingtrends.co/trends/skincare-trends-2026) | ✅ 83 mentions « پپتید » |
| **Acide azélaïque** | 368 000 recherches/mois, **+83 %** | ✅ 10 mentions |
| **Acide tranexamique** | Forte croissance | ✅ 37 mentions |
| **Ectoin, bakuchiol, rétinal, squalane** | Courants 2026 | ✅ 9 / 15 / 16 / 20 mentions |
| **Skin longevity** remplace « anti-âge » | Changement de vocabulaire | ✅ 6 mentions |
| **Soin du cuir chevelu** (« skinification » du cheveu) | Tendance majeure | ✅ 44 mentions « پوست سر » |
| **Formulations sans eau** / upcyclées | Pression réglementaire | ✅ 5 mentions |
| **Astaxanthine** | 301 000 recherches/mois, **+307 %** [10](https://www.risingtrends.co/trends/skincare-trends-2026) | ❌ **ABSENT — lacune** |

**Bilan de couverture : 24 termes porteurs sur 25 sont déjà présents.** La seule
lacune réelle est l'**astaxanthine**, l'actif à la plus forte croissance (+307 %).
C'est le sujet d'article prioritaire recommandé à la section 6.

---

## 3. Diagnostic : les trois défauts qui pénalisaient le référencement

L'analyse du contenu réel (et non du code) a mis en évidence trois défauts mesurables.

### 3.1 Meta descriptions dupliquées sur les 113 articles

Les 113 extraits commençaient **tous** par la même formule :

> راهنمای جامع آزمایشگاهی و صنعتی «*TITRE*»: بررسی مکانیسم مولکولی، دوز دقیق مواد اولیه (…)، تنظیم pH…

Puis **recopiaient le titre**. Une fois tronqués à 160 caractères par
`descriptionSeo()`, Google n'affichait plus que le titre en double — soit
**113 meta descriptions quasi identiques**, un facteur de déclassement classique.

### 3.2 Titres trop longs

Les titres allaient de **80 à 139 caractères**, alors que Google n'en affiche
qu'environ 65. Plus de la moitié du titre — et souvent le mot-clé de fin — était
invisible dans les résultats de recherche.

### 3.3 Résumés de cours et de livres standardisés

- **31/31** résumés de cours : `در این دوره، X را به‌صورت نظام‌مند و کاربردی می‌آموزید و آن را در طراحی یک فرمول قابل اجرا به کار می‌برید.` — seule la variable X changeait.
- **52/55** résumés de livres : le sous-titre était répété (alors qu'il est déjà affiché séparément), suivi d'un bloc « مناسب برای » identique.

---

## 4. Corrections appliquées

Toutes portent sur `data/*.json` — **fichiers de contenu, jamais le code**.

### 4.1 Articles (113)

| Champ | Avant | Après |
|---|---|---|
| `titre` | 80 à 139 caractères | **≤ 65** (moyenne 52) |
| `extrait` | 331 à 552 car., 113 formules identiques | **72 à 154 car., 113 textes uniques** |
| Doublons de titres | — | **0** |
| Doublons d'extraits | 113 quasi-identiques | **0** |

**Méthode des titres** : coupe à une frontière syntaxique propre (`؛`, `:`, `—`, `،`)
avec suppression des conjonctions et prépositions pendantes (« و », « در اقلیم »,
« با موم‌های »). **111 titres sur 113 conservent strictement leur début d'origine** :
rien n'a été réécrit, seul le débordement invisible a été retiré.

**Méthode des descriptions** : motif « **mot-clé : information complémentaire** ».
Le deux-points a été choisi parce qu'il fonctionne avec n'importe quel mot-clé, là
où l'insertion du mot-clé comme sujet produisait des phrases cassées. La description
apporte une information **que le titre ne donne pas**, et cite pour 64 articles sur
113 les **ingrédients INCI réellement présents dans le corps du texte** — ces noms
sont eux-mêmes des requêtes de longue traîne très qualifiées.

### 4.2 Cours (31) et livres (55)

- Résumés de cours reconstruits à partir du sous-titre réel, du niveau, de la durée
  et du nombre de séances, avec cinq variantes de formulation en rotation.
- Résumés de livres : suppression de la redondance avec le sous-titre, conservation
  des informations utiles (pagination, nombre de sections, public), et quatre
  variantes de présentation du public.

### 4.3 Contrôle qualité automatisé

Après application, vérification sur les 113 articles :

```
titres se terminant par un mot suspendu   : 0
mots-clés cassés avant « : »              : 0
titres > 65 caractères                    : 0
extraits > 160 caractères                 : 0
extraits vides / titres vides             : 0
doublons d'extraits                       : 0
doublons de titres                        : 0
blocs de contenu préservés                : 113/113
slugs inchangés                           : 113/113
```

---

## 5. Résultats vérifiés

| Vérification | Avant | Après |
|---|---|---|
| `npm run seo:audit` — pages en défaut | **162** | **0** |
| Meta description > 170 caractères | 162 | 0 |
| `<title>` > 70 caractères | ~160 | 0 |
| `npm run typecheck` | 0 erreur | 0 erreur |
| `npm run build` | succès | succès |
| `npm run test:security` | 37/37 | **37/37** (non régressif) |
| `npm run test:auth` | 41/41 | **41/41** (non régressif) |

Le crawler a parcouru **212 pages, toutes en 200**, sans lien mort, avec canonical,
Open Graph et JSON-LD présents.

---

## 6. Ce qui n'a PAS pu être modifié (nécessite une intervention technique)

Conformément à votre consigne, **aucun fichier de code n'a été touché**. Les
optimisations suivantes relèvent du code et sont donc signalées, pas appliquées.

| # | Optimisation | Fichier concerné (code) | Pourquoi c'est du code |
|---|---|---|---|
| 1 | **Textes alternatifs (`alt`) des images** | `app/**/page.tsx`, `components/*.tsx` | Les `alt` sont écrits dans le JSX. Le crawler n'en signale aucun manquant, mais un `alt` descriptif (et non générique) améliorerait le référencement image. |
| 2 | **Titres et textes des pages statiques** (accueil, catégories, à propos, présentiel, à distance) | `app/page.tsx`, `app/about/page.tsx`, `app/courses/page.tsx`, `app/books/page.tsx`, `app/in-person/page.tsx`, `app/distance-learning/page.tsx` | Ces textes sont **codés en dur dans le JSX**. Les enrichir nécessiterait d'éditer les composants. |
| 3 | **Balises `<title>` et meta descriptions des pages statiques** | exports `metadata` dans `app/**/page.tsx` | Définis dans le code, pas dans les données. |
| 4 | **Structure des titres (H1/H2/H3)** des pages | `app/**/page.tsx` | Le balisage sémantique dépend du JSX. |
| 5 | **Maillage interne** entre articles | `app/blog/[slug]/page.tsx` | Les « articles liés » sont calculés dans le composant. |
| 6 | **Données structurées enrichies** (`FAQPage` sur la FAQ, `Review`/`AggregateRating` sur les livres) | `app/faq/page.tsx`, `app/books/[slug]/page.tsx` | Le JSON-LD est construit dans le code. |
| 7 | **Nouvel article sur l'astaxanthine** (lacune identifiée, +307 %) | `data/articles.json` | ⚠️ Celui-ci **pourrait** être fait sans toucher au code (c'est de la donnée), mais il s'agit d'une **création de contenu de fond**, pas d'une optimisation : je ne l'ai pas rédigé de ma propre initiative. |

### Remarque importante sur les pages statiques

Le site tire l'essentiel de son contenu des fichiers JSON (113 articles, 55 livres,
31 cours) — c'est ce qui a permis une optimisation complète **sans écrire une ligne
de code**. Les pages « vitrines » (accueil, à propos, catégories, présentiel, à
distance) ont en revanche leur texte **codé en dur dans les composants React**.
Les optimiser suppose d'accepter une modification de `app/**/page.tsx`.

---

## 7. Script ajouté

`scripts/optimisation-seo-contenu.mjs` — optimisation éditoriale rejouable.

```bash
node scripts/optimisation-seo-contenu.mjs            # simulation, rapport seul
node scripts/optimisation-seo-contenu.mjs --appliquer # écrit dans data/*.json
```

Il n'écrit **que** dans `data/`. Il est idempotent : relancé, il ne modifie que ce
qui doit l'être. Il documente lui-même les trois défauts corrigés et les règles
linguistiques appliquées (frontières de coupure, conjonctions pendantes, motif
« mot-clé : information »).
