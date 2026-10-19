# Audit SEO complet — octobre 2026

**Site :** plateforme de formation à la formulation cosmétique (persan, RTL)
**Périmètre :** 210 pages crawlées · 113 articles · 55 livres · 31 cours · 8 questions de FAQ
**Date :** 20 octobre 2026
**Contrainte respectée :** aucune modification de code. Seuls les contenus, les
champs éditoriaux et les métadonnées éditoriales existantes ont été modifiés.

---

## 1. Méthode et outils

### 1.1 Ce qui a été utilisé

| Outil | Rôle | Disponibilité |
|---|---|---|
| `scripts/audit-seo-pages.mjs` | **Crawler maison**, substitut à Screaming Frog | ✅ écrit pour cet audit |
| `scripts/seo-audit.mjs` | Audit des métadonnées sur les 210 routes | ✅ existant |
| `scripts/optimisation-seo-contenu.mjs` | Réécriture titres / extraits / intertitres | ✅ existant, étendu |
| `scripts/optimisation-seo-fiches.mjs` | Réécriture FAQ et fiches livres/cours | ✅ écrit pour cet audit |
| Sources sectorielles 2026 | Tendances ingrédients, volumes internationaux | ✅ 8 sources |
| Pages de résultats persanes | Vocabulaire réel des concurrents | ✅ 5 sources |

### 1.2 Ce qui n'a pas pu être utilisé — et pourquoi

**Transparence nécessaire, car vous aviez demandé ces trois outils :**

- **Google Trends** — aucun accès API depuis cet environnement. Les courbes de
  tendance citées proviennent donc de **sources secondaires** (articles
  sectoriels 2026 qui citent elles-mêmes Trends). Fiables pour la direction,
  pas pour le chiffre exact.
- **Screaming Frog SEO Spider** — logiciel de bureau, non installable ici.
  Remplacé par `scripts/audit-seo-pages.mjs`, qui reproduit l'essentiel de
  l'analyse : statuts, balises de titre, H1/H2/H3, méta-descriptions, liens
  internes en isolant le contenu du pied de page, profondeur de clic, pages
  orphelines, données structurées, volumétrie de mots.
- **Rank Math** — extension WordPress. Le site est en **Next.js 16**, sans
  WordPress : l'outil n'a simplement pas de point d'entrée.

### 1.3 Limite à connaître sur les volumes

Les volumes chiffrés disponibles concernent le marché **anglophone**. Aucun
volume fiable n'a pu être obtenu pour les requêtes **persanes** — cela demande
un outil payant connecté au marché iranien.

En conséquence, les mots-clés persans sont classés par **priorité stratégique**
(intention, concurrence observée dans les pages de résultats, couverture
actuelle du site), **pas** par volume. Chaque fois qu'un chiffre apparaît, sa
source est précisée. Les cases « volume » non renseignées sont laissées vides
plutôt qu'estimées.

---

## 2. Mots-clés prioritaires et intention de recherche

### 2.1 Intention commerciale — les pages qui vendent

| Mot-clé (persan) | Traduction | Intention | Priorité |
|---|---|---|---|
| دوره فرمولاسیون محصولات آرایشی | formation formulation cosmétique | Transactionnelle | ★★★ |
| آموزش فرمولاسیون آرایشی و بهداشتی | enseignement formulation cosmétique | Informationnelle → achat | ★★★ |
| دوره تخصصی فرمولاسیون | formation spécialisée formulation | Transactionnelle | ★★★ |
| کتاب فرمولاسیون آرایشی | livre de formulation cosmétique | Transactionnelle | ★★★ |
| کلاس کرم‌سازی | cours de fabrication de crèmes | Transactionnelle | ★★ |
| آموزش صابون‌سازی | cours de savonnerie | Transactionnelle | ★★ |

### 2.2 Intention technique — les pages qui assoient l'autorité

| Mot-clé | Traduction | Intention | Couverture actuelle |
|---|---|---|---|
| مواد اولیه آرایشی و بهداشتی | matières premières cosmétiques | Informationnelle | ✅ forte |
| امولسیون O/W و W/O | émulsions H/E et E/H | Informationnelle | ✅ forte |
| رئولوژی و ویسکوزیته | rhéologie et viscosité | Informationnelle | ✅ 411 occurrences |
| سورفکتانت | tensioactifs | Informationnelle | ✅ 253 occurrences |
| تست پایداری | tests de stabilité | Informationnelle | ✅ forte |
| تست چالش میکروبی ISO 11930 | challenge test ISO 11930 | Navigationnelle | ✅ 122 occurrences |
| PIF / IFDA / ISIRI | dossier produit / réglementation Iran | Navigationnelle | ✅ 124 / 232 / 231 |
| pH تست | test de pH | Informationnelle | ✅ forte |

### 2.3 Tendances 2026 — vérification de couverture

Un balayage du corpus (2 529 349 caractères) montre que **24 des 25 termes de
tendance 2026 sont déjà présents** :

| Tendance | État | Signal de croissance |
|---|---|---|
| رتینول / رتینوئید | ✅ couvert | marché établi |
| پپتید | ✅ 83 occurrences | peptides, GHK-Cu, EGF |
| نیاسین‌آمید | ✅ 75 occurrences | marché établi |
| سرامید | ✅ 59 occurrences | « skin barrier » **+200 %** (Trends, via source secondaire) |
| ترانکزامیک اسید | ✅ 37 occurrences | acide tranexamique |
| پوست سر | ✅ 44 occurrences | « skinification » du cuir chevelu |
| PDRN / اگزوزوم | ✅ couvert | **+88 %** |
| آستاگزانتین | ❌ **absent** | **301 000 recherches/mois, +307 %** |

**Un seul manque réel : l'astaxanthine.** C'est un antioxydant caroténoïde en
très forte croissance, et le site n'en parle nulle part. Voir §6 — cet ajout est
une création de contenu, signalée, pas réalisée.

> Remarque éditoriale : la tendance de fond 2026 est le passage de
> « anti-âge » à la **longévité cutanée**, la priorité donnée à la **barrière
> cutanée**, la montée des **biotechnologies et de la fermentation**, et les
> restrictions sur les **silicones**. Le corpus est déjà aligné sur ces axes.

---

## 3. État des lieux des 210 pages

Crawl complet, **210 URL, 210 en statut 200**, aucune erreur.

### 3.1 Ce qui est sain

| Indicateur | Résultat |
|---|---|
| Pages sans H1 | **0** |
| Pages avec plusieurs H1 | **0** |
| Titres trop longs (> 60 caractères) | **0** |
| Descriptions manquantes | **0** |
| Descriptions trop courtes (< 60) ou trop longues (> 170) | **0** |
| Liens internes morts | **0** |
| Titres en double | **0** |
| Mots par page | moyenne **2 665** (min 66, max 4 243) |
| Liens de contenu | **1 230** au total |

Les fondamentaux sont propres. Les défauts sont ailleurs.

### 3.2 Les trois défauts structurels mesurés

**Défaut 1 — 77 articles orphelins (le plus grave)**

77 articles sur 113 ne reçoivent **aucun lien interne** depuis le contenu d'une
autre page. Ils ne sont atteignables que par le sitemap. Cause identifiée avec
précision, voir §5.1.

**Défaut 2 — 86 pages à plus de 3 clics de l'accueil, ou inatteignables**

Conséquence directe du défaut 1, aggravée par le hub du blog qui n'expose que
24 articles sur 113 dans son HTML initial (voir §5.2).

**Défaut 3 — 113 articles partageant 3 structures d'intertitres**

Avant correction, les 113 articles n'avaient que **3 combinaisons distinctes**
d'intertitres H2 (89 articles avec l'une, 16 avec l'autre, 8 avec la troisième),
qui ne différaient que par **un seul intertitre sur huit**. Et **112 articles sur
113 n'avaient aucun intertitre mentionnant leur propre sujet**.

Autrement dit : un article sur les conservateurs et un article sur les shampooings
avaient des plans d'intertitres quasi identiques. C'est un signal de contenu
généré en série, et l'occasion manquée de placer le vocabulaire que les
formulateurs recherchent réellement.

**Corrigé** — voir §4.1.

---

## 4. Optimisations appliquées

### 4.1 Intertitres H2 des 113 articles — le chantier principal

**Ce qui a été fait :** 904 intertitres réécrits.

| Indicateur | Avant | Après |
|---|---|---|
| Structures H2 distinctes | **3** pour 113 articles | **113 / 113** |
| Articles dont un H2 cite le sujet | **1 / 113** | **113 / 113** |

**Contrôle anti-bourrage, appliqué délibérément :** une première version du
générateur répétait le mot-clé dans les huit intertitres. Elle a été **rejetée
et remplacée** : le mot-clé n'apparaît désormais que dans **3 intertitres sur 8**
au maximum. Les cinq autres sont construits à partir du vocabulaire technique
réellement présent dans le corps de l'article (noms INCI, termes de procédé),
avec trois variantes par emplacement, choisies par hachage du slug.

**Vérifications :** 8 intertitres par article (inchangé) · aucun bloc ajouté ni
supprimé · **tous les paragraphes `p` intacts**, seul le texte des blocs `h2` a
bougé · structure unique confirmée sur le HTML rendu, pas seulement dans les
données.

**Exemple — article « choisir son système conservateur » :**

| Avant | Après |
|---|---|
| ۱. مبانی بیوشیمیایی، فیزیکوشیمیایی و مکانیسم اثر در مقیاس مولکولی | ۱. مبانی انتخاب سیستم نگهدارنده: از شیمی و فیزیکوشیمی تا مکانیسم عملکرد |
| ۲. کالبدشکافی مواد اولیه کلیدی (INCI)، دوزهای بهینه و هم‌افزایی عملکردی | ۲. انتخاب مواد اولیه: دوزها، جایگزین‌ها و تداخل‌های رایج |
| ۳. طراحی فرمول پایه مرجع (Benchmark Master Formula) و استوکیومتری درصدها | ۳. طراحی فرمول پایه: نقش پایداری در توازن درصدها |
| ۴. پروتکل گام‌به‌گام ساخت در آزمایشگاه (SOP) و مهندسی انتقال به مقیاس صنعتی (Scale-Up) | ۴. اجرای آزمایشگاهی: روش ساخت، دما، هموژنیزاسیون و Scale-Up |
| ۵. عیب‌یابی آزمایشگاهی (Troubleshooting): چرا فرمول خراب می‌شود و چگونه آن را نجات دهیم؟ | ۵. وقتی نتیجه درست از آب درنمی‌آید: تشخیص علت و اصلاح فرمول |
| ۶. پروتکل کنترل کیفیت (QC)، آزمون پایداری، میکروبیولوژی و الزامات قانونی ایران (IFDA / ISIRI) | ۶. کنترل کیفیت و پایداری: آزمون‌های مرتبط با pH |
| ۷. بررسی تعاملات بین‌سطحی، سینتیک نفوذ پوستی و پروفایل حسی (Sensory Tribology) | ۷. تکرارپذیری، تحلیل آماری و مستندسازی نتایج |
| ۸. چک‌لیست ممیزی پیش از تولید انبوه و پرسش‌های کلیدی فرمولیست در آزمایشگاه | ۸. جمع‌بندی و چک‌لیست ممیزی برای فرمولیست |

La version de droite reste technique et professionnelle, mais elle est
spécifique à l'article et elle descend vers le vocabulaire de laboratoire
(dosages, pH, homogénéisation, Scale-Up) plutôt que vers des formules
interchangeables.

### 4.2 Questions de la FAQ — 8 reformulées

**Principe :** se rapprocher de la façon dont une personne formule réellement sa
recherche, sans inventer de réponse. Les chiffres ajoutés sont **calculés depuis
les données du site**, pas estimés.

| Avant | Après |
|---|---|
| دوره‌ها به‌صورت آنلاین برگزار می‌شوند؟ | آیا دوره‌های فرمولاسیون آرایشی به‌صورت آنلاین برگزار می‌شوند؟ |
| پس از خرید کتاب دیجیتال، چگونه به آن دسترسی دارم؟ | پس از خرید کتاب دیجیتال فرمولاسیون، چگونه به فایل PDF دسترسی پیدا می‌کنم؟ |
| آیا گواهی‌نامه پایان دوره صادر می‌شود؟ | آیا پس از پایان دوره فرمولاسیون، گواهی‌نامه معتبر صادر می‌شود؟ |
| برای شرکت در دوره‌ها به پیش‌نیاز خاصی نیاز دارم؟ | برای یادگیری فرمولاسیون آرایشی چه پیش‌نیازی لازم است؟ آیا می‌توان از صفر شروع کرد؟ |
| مواد اولیه و ابزار مورد نیاز را از کجا تهیه کنم؟ | مواد اولیه و تجهیزات آزمایشگاهی فرمولاسیون را از کجا تهیه کنم؟ |
| امکان پرداخت اقساطی وجود دارد؟ | آیا امکان پرداخت اقساطی یا ثبت‌نام گروهی برای دوره‌ها وجود دارد؟ |
| کتاب‌های دیجیتال با چه فرمتی هستند؟ | کتاب‌های دیجیتال فرمولاسیون در چه فرمتی ارائه می‌شوند؟ PDF یا ePub؟ |
| اگر در حین دوره سؤالی داشته باشم چه کنم؟ | در طول دوره فرمولاسیون چگونه پاسخ سؤالات تخصصی‌ام را دریافت کنم؟ |

Les questions courtes en contexte (« Les cours ont-ils lieu en ligne ? »)
deviennent des requêtes complètes, telles qu'elles sont tapées hors du site.

**Réponses enrichies par des faits vérifiés :** 31 cours · 304 heures · 124
séances · 55 ouvrages · accès permanent depuis « دوره‌های من » et « کتابخانه من ».

### 4.3 Fiches livres (55) et cours (31) — descriptions réécrites

**Livres — 55/55.** La description répétait le titre, le sous-titre et le
public. Elle devient un texte de présentation autonome, construit depuis les
champs réels de la fiche.

> **Avant** — *خواندن فهرست مواد اولیه (INCI)*
> از دستور زبان نام‌ها و قواعد ترتیب تا شناخت خانواده‌های مواد، برآورد غلظت از
> جایگاه، تله‌های برچسب، ایمنی و آلرژن‌ها…
> *(suivi du titre et du public, en double)*
>
> **Après** — از دستور زبان نام‌ها و قواعد ترتیب تا شناخت خانواده‌های مواد،
> برآورد غلظت از جایگاه، تله‌های برچسب، ایمنی و آلرژن‌ها، نوشتن فهرست درست برای
> فرمولاتور و پنج برچسب مرجع. در ۱۷۴ صفحه و ۲۰ بخش، با رویکرد آزمایشگاهی و
> فرمول‌های قابل اجرا تدوین شده است. ویژهٔ فرمولاتورها و تولیدکنندگانی که به
> فرمولِ قابل اجرا نیاز دارند. فرمت PDF با کیفیت چاپ؛ پس از خرید، دانلود نامحدود
> و دسترسی دائمی از «کتابخانه من».

**Cours — 31/31.** Même approche, avec les matières premières réellement
traitées dans le cours et le volume horaire réel.

> **Avant** — در این دوره، از بریف فنی و سازگاری فازها تا پیش‌بینی پایداری محصول
> را به‌صورت نظام‌مند و کاربردی می‌آموزید…
>
> **Après** — از بریف فنی و سازگاری فازها تا پیش‌بینی پایداری محصول. در ۴ جلسه و
> ۱۰ ساعت، با ۴ ماژول آموزشی از مفاهیم پایه تا اجرای عملی. مواد اولیهٔ
> بررسی‌شده: Propanediol، Sodium Phytate، Tocopherol. مناسب برای همهٔ سطوح.

### 4.4 Titres tronqués en pleine parenthèse — 10 corrigés

**Défaut trouvé au cours de cet audit, hérité du chantier précédent.**

10 titres se terminaient au milieu d'une parenthèse, ce qui se lit comme une
erreur tant dans les résultats de recherche que sur la page :

| Avant | Après |
|---|---|
| حلال‌ها، گلیکول‌ها و ارتقادهنده‌های نفوذ پوستی (Penetration | حلال‌ها، گلیکول‌ها و ارتقادهنده‌های نفوذ پوستی |
| بیوپلیمرها و پلی‌ساکاریدهای عملکردی (Pullulan, Inulin, | بیوپلیمرها و پلی‌ساکاریدهای عملکردی |
| فرمولاسیون ضدآفتاب‌های شیمیایی و هیبریدی نسل جدید (Tinosorb S, | فرمولاسیون ضدآفتاب‌های شیمیایی و هیبریدی نسل جدید |
| فرمولاسیون لایه‌بردارهای آنزیمی (پاپائین | فرمولاسیون لایه‌بردارهای آنزیمی |
| فرمولاسیون تخصصی لوسیون‌های بدن درمانی برای پوست مرغی (Keratosis | فرمولاسیون تخصصی لوسیون‌های بدن درمانی برای پوست مرغی |
| فرمولاسیون تخصصی کرم‌های سفت‌کننده گردن و دکلته (Tech-Neck & | فرمولاسیون تخصصی کرم‌های سفت‌کننده گردن و دکلته |
| فرمولاسیون تخصصی محصولات موی فر و مجعد (Curl Defining Creams & | فرمولاسیون تخصصی محصولات موی فر و مجعد |
| آزمون چالش میکروبی (Challenge Test | آزمون چالش میکروبی |
| مهندسی سازگاری فرمول با بسته‌بندی آرایشی (Packaging | مهندسی سازگاری فرمول با بسته‌بندی آرایشی |
| فرمولاسیون تخصصی کرم‌ها و ژل‌های روشن‌کننده نواحی حساس بدن (زیر | فرمولاسیون تخصصی کرم‌ها و ژل‌های روشن‌کننده نواحی حساس بدن |

Le fragment entre parenthèses n'étant qu'un complément (le nom latin ou anglais
du sujet), le titre reste complet et exact une fois ce fragment retiré. Rien
d'utile n'a été supprimé : la précision qu'il apportait figure dans le corps de
l'article.

**La cause a aussi été corrigée dans le générateur**, pour que le défaut ne
revienne pas : la fonction de raccourcissement laissait passer une parenthèse
ouverte. Elle repère désormais la première parenthèse non fermée — en comptant
la profondeur, pour traiter correctement les parenthèses imbriquées — et coupe
avant elle.

### 4.5 Deux défauts du générateur corrigés au passage

Ils ne changeaient pas le contenu publié, mais rendaient l'outil peu fiable :

1. **Le générateur se nourrissait de sa propre sortie.** L'extraction du
   vocabulaire technique lisait *tous* les blocs de l'article, y compris les
   intertitres H2 qu'elle venait de réécrire. Relancer le script produisait donc
   un résultat différent à chaque exécution — 26 articles changeaient d'une
   passe à l'autre. L'extraction ne lit maintenant que la prose, hors
   intertitres.
2. **Contrôle d'idempotence ajouté.** Le générateur a été exécuté deux fois de
   suite : **0 différence** sur les titres, les extraits et les intertitres. Le
   résultat est donc reproductible, condition pour que vous puissiez relancer
   l'outil sans mauvaise surprise.

### 4.6 Titres et extraits — état final vérifié

| Indicateur | Résultat |
|---|---|
| Titres uniques | **113 / 113** |
| Longueur des titres | min 18 · moy 51 · **max 64** caractères |
| Titres à parenthèse déséquilibrée | **0** |
| Titres finissant sur une ponctuation | **0** |
| Extraits uniques | **113 / 113** |
| Longueur des extraits | min 72 · moy 107 · max 154 |
| Extraits tronqués (mot-clé coupé) | **0** |
| Extraits citant une nomenclature INCI réelle | 64 / 113 |
| Slugs | inchangés |
| Blocs de texte `p` | intacts — seuls les H2 ont été réécrits |

---

## 5. Liens internes et pied de page

### 5.1 Les 77 articles orphelins — cause exacte et correctif

**Cause.** Dans `app/blog/[slug]/page.tsx`, les « articles liés » sont choisis
en prenant les trois premiers de la même catégorie. Les catégories sont très
inégales (39 articles en dermocosmétique, 8 en savonnerie) : dès qu'une
catégorie compte trois articles ou plus, **ce sont toujours les trois mêmes** qui
sont mis en avant, et les suivants ne sont jamais cités par personne.

Un comptage le confirme : les 113 articles pointent chacun vers un cours
(`coursLie`), mais **aucun article ne pointe vers un autre article**.

**Correctif préparé, non appliqué** — il touche au code. Le principe : deux
voisins « en anneau » (l'article de rang *N* cite ceux de rangs *N+1* et *N+2*,
modulo le total), ce qui garantit mathématiquement que chaque article est cité
par au moins deux autres, complétés par un ou deux articles de la même catégorie
pour la pertinence thématique.

**Gain attendu : 77 articles orphelins → 0.**
Fichier complet et bloc de code prêt à coller : `docs/a-integrer/README.md` §2.

### 5.2 Hub du blog — 89 articles invisibles

La page `/blog` n'expose que 24 articles sur 113 dans son HTML initial. Les 89
autres apparaissent après un clic. Les moteurs qui n'exécutent pas le JavaScript
ne les découvrent donc pas depuis le hub.

**Correctif préparé, non appliqué** — une ligne à modifier dans
`components/BlogCatalog.tsx`. Deux options sont détaillées au §3 de
`docs/a-integrer/README.md`, dont une qui préserve exactement l'ergonomie
actuelle.

### 5.3 Pied de page — constat et proposition

**Constat — 14 destinations, et deux manques :**

- ✅ Toutes les sections majeures sont présentes : cours, formation en présentiel,
  formation à distance, livres, blog, FAQ, à propos, contact, compte, conditions,
  confidentialité.
- ❌ **La page d'accueil n'a aucun lien dans le pied de page.** Le bloc de marque
  n'est pas cliquable.
- ❌ **Aucune fiche cours ni aucun livre n'est lié** depuis le pied de page, alors
  que ce sont les pages à intention commerciale.

**Proposition — fichier complet prêt à copier dans `docs/a-integrer/Footer.tsx` :**

1. Le bloc de marque devient un lien vers l'accueil.
2. Deux colonnes ajoutées : **« دوره‌های پرطرفدار »** et **« کتاب‌های مرجع »**,
   soit 8 liens vers des pages à intention commerciale, diffusés sur les 210 pages.
3. Les cibles ne sont pas choisies au hasard : ce sont les cours de niveau
   *مبتدی* ou *همه سطوح* (meilleures portes d'entrée) et les ouvrages les plus
   complets par pagination — sélection faite depuis les données réelles.

### 5.4 Ce qui est déjà correct

- `/faq` dispose d'un H1 et d'un balisage `FAQPage` complet intégrant les 8
  questions-réponses — c'est le bon dispositif pour les résultats enrichis.
  *(Les questions elles-mêmes ne sont pas dans des balises de titre ; c'est un
  point mineur, qui demanderait une modification de code.)*
- Aucun lien mort, aucun titre dupliqué, canoniques présents partout.

---

## 6. Ce qui n'a pas pu être modifié

**Aucun de ces points n'a été traité**, conformément à la consigne de ne pas
toucher au code. Ils sont listés par ordre d'importance.

### Nécessitant une modification de code

| # | Point | Fichier | Impact |
|---|---|---|---|
| 1 | **77 articles orphelins** | `app/blog/[slug]/page.tsx` | ★★★ |
| 2 | Hub du blog limité à 24 articles | `components/BlogCatalog.tsx` | ★★★ |
| 3 | Aucun lien cours/livre dans le pied de page | `components/Footer.tsx` | ★★ |
| 4 | Accueil absent du pied de page | `components/Footer.tsx` | ★★ |
| 5 | Textes des pages statiques (accueil, à propos, présentiel, à distance) figés dans le code | `app/**/page.tsx` | ★★ |
| 6 | Balises `metadata` de ces mêmes pages | `app/**/page.tsx` | ★★ |
| 7 | Structure H1/H2/H3 des pages statiques | `app/**/page.tsx` | ★ |
| 8 | Attributs `alt` des images | JSX des composants | ★ |
| 9 | Données structurées enrichies (`Review`, `Rating`) | `app/**/page.tsx` | ★ |
| 10 | Pagination de la boutique (55 livres en une page) | `app/books/page.tsx` | ★ |

Les points **1, 2, 3, 4** sont prêts à intégrer dans `docs/a-integrer/`.

### Nécessitant une création de contenu

| Point | Note |
|---|---|
| **Article sur l'astaxanthine** | Seul réel manque du corpus : +307 %, 301 000 recherches/mois. Non rédigé — c'est une création, pas une optimisation. |

### Points mineurs relevés au crawl

- 2 pages sans JSON-LD
- 2 pages sans H2 (`/contact`, `/faq`) — `/faq` compense par son balisage `FAQPage`

---

## 7. Fichiers modifiés et vérifications

### 7.1 Fichiers de contenu modifiés

| Fichier | Modification |
|---|---|
| `data/articles.json` | 904 intertitres H2 réécrits · 10 titres réparés · extraits régénérés (113 articles) |
| `data/faq.json` | 8 questions reformulées, réponses enrichies de faits vérifiés |
| `data/books.json` | 55 descriptions réécrites |
| `data/courses.json` | 31 descriptions réécrites |

### 7.2 Scripts

| Fichier | Rôle |
|---|---|
| `scripts/audit-seo-pages.mjs` | **nouveau** — crawler SEO, substitut à Screaming Frog |
| `scripts/optimisation-seo-fiches.mjs` | **nouveau** — réécriture FAQ et fiches |
| `scripts/optimisation-seo-contenu.mjs` | étendu — passe de réécriture des H2 |

### 7.3 Documentation

| Fichier | Contenu |
|---|---|
| `docs/SEO-AUDIT-COMPLET-2026-10.md` | ce rapport |
| `docs/audit-pages.json` | inventaire complet des 210 pages crawlées |
| `docs/a-integrer/README.md` | patchs prêts à coller (orphelins, hub, blog) |
| `docs/a-integrer/Footer.tsx` | pied de page optimisé, prêt à copier |

### 7.4 Vérifications exécutées — tous verts

| Vérification | Résultat |
|---|---|
| `npm run typecheck` | **0 erreur** |
| `npm run build` | **réussi** |
| `npm run seo:audit` | **0 page en défaut** (210 routes) |
| `npm run test:unit` | **41 / 41** |
| `npm run test:security` | **37 / 37** (avec `TRUST_PROXY=1`) |
| Crawl des 210 pages | **210 × statut 200** |
| Structures H2 uniques | **113 / 113** confirmé sur le HTML rendu |
| Idempotence du générateur | **0 différence** sur deux exécutions consécutives |
| Intégrité des blocs | slugs inchangés, aucun bloc ajouté ni supprimé, paragraphes intacts |

---

## 8. Reste à faire de votre côté

Ces points dépendent de votre environnement, pas du dépôt.

1. **Intégrer les patchs** de `docs/a-integrer/` — l'orphelinat des 77 articles
   est le gain le plus important de cet audit, et il demande votre validation.
2. `npm run hash:admin "<mot de passe>"` puis renseigner `ADMIN_PASSWORD_HASH`
   dans `.env` — le mot de passe en clair reste un prérequis de sécurité.
3. `TRUST_PROXY=1` derrière un reverse-proxy, sans quoi la limitation de débit
   compte toutes les requêtes comme une seule adresse IP.
4. `npm run test:visual` — impossible ici (pas de navigateur installable), à
   lancer localement.
5. **Mesurer les volumes persans** avec un outil connecté au marché iranien si
   vous souhaitez passer d'une priorité stratégique à une priorité chiffrée.
