# Prompt maître — Collection « Livres spécialisés » (فارسی)

> **Nature de ce document.** Brief éditorial réutilisable pour **chaque** ouvrage de la collection
> de livres numériques persans de la plateforme *آموزش فرمولاسیون*. Langue des instructions :
> **français**. Langue des livres produits : **persan (fa)**, y compris la terminologie scientifique.
> Les paramètres `{{...}}` doivent être renseignés **avant** chaque génération (§ Annexe A).
>
> Dernière révision : 2026-10-13.

---

## 0. Contexte du projet et positionnement (contrainte de départ)

Plateforme éducative persane (RTL) de formation à la formulation cosmétique et d'hygiène :
cours, boutique de livres numériques, blog scientifique, comptes utilisateurs, admin.
Esthétique « naturel / laboratoire / élégant », palette pine `#1e5c4f` (primaire) / brass `#a67c34`
(accent), fonds crème, police **Vazirmatn**.

**Contenus déjà présents — à ne PAS dupliquer :**

| Contenu existant | Emplacement | Portée |
|---|---|---|
| *Complete Guide to Cosmetic Formulation* (~212 p., EN) | `data/books.json` + `content/books/` | Brief → formule → procédé → stabilité (méthode générale) |
| *Handmade Soap Making* (~168 p., EN) | idem | Saponification, procédé froid/chaud, 15 erreurs |
| *Stable Emulsions Lab Notebook* (~124 p., EN) | idem | HLB, émulsifiants, 8 études de cas |
| Guide général FR/FA (31 chapitres, ~75 p.) | `content/livres/formulation-cosmetique-fa/` | Panorama : matière première, procédés, familles de produits, qualité |
| Brouillon *نیاسین‌آمید* | `content/livres/niacinamide-fa/` | Actif niacinamide (première version, à enrichir) |
| Brouillon *ویتامین C پایدار* | `content/livres/vitamine-c-fa/` | Vitamine C stabilisée (première version, à enrichir) |
| Blog : 113 articles scientifiques | `data/articles.json` | Actifs, émulsions, surfactants, solaire, QC, savon |
| 31 cours | `data/courses.json` | Parcours pédagogiques |
| Plan éditorial de 50 sujets | `content/manuscrits/PLAN-50-LIVRES.md` | Feuille de route de la collection |

**Conséquence :** chaque nouveau livre doit **approfondir** un actif, une catégorie-produit, une
technique, une méthode de mesure ou un cadre réglementaire — jamais réécrire le « guide général »,
un chapitre du guide général, ou un article de blog. La carte de couverture et les zones blanches
sont tenues à jour dans `content/manuscrits/CARTE-DUPLICATION-CONTENUS.md`.

---

## 1. Objectif

Produire des ouvrages **scientifiques, pédagogiques et pratiques** sur la formulation des produits
cosmétiques et d'hygiène, en persan de qualité, au niveau d'un **vrai livre de référence
professionnel** — ni compilation d'articles, ni notes de cours.

---

## 2. Public cible et positionnement

- **Public** : étudiants en cosmétique/chimie, formulateurs débutants et confirmés, professionnels
  (R&D, contrôle qualité, affaires réglementaires, indépendants et laboratoires iraniens).
- **Niveau** : rigoureux sur le fond, accessible sur la forme. Les concepts essentiels restent
  compréhensibles par un non-spécialiste, sans sacrifier la précision technique attendue par un
  formulateur en exercice.
- **Ton** : scientifique, factuel, didactique ; persan naturel, professionnel et correct
  (terminologie cosmétique normalisée, noms INCI en latin entre parenthèses quand utile).

---

## 3. Langue et style rédactionnel

1. **Persan exclusivement** : titres, sous-titres, légendes, glossaire, encadrés, bibliographie.
   Les références occidentales gardent leur titre original + traduction/translittération.
2. **Rigueur scientifique** : connaissances fiables et vérifiables ; mécanismes physico-chimiques
   expliqués, jamais seulement énoncés.
3. **Accessibilité progressive** : tout terme technique est défini à sa première apparition ;
   progression du fondamental vers l'avancé.
4. **Modèle rédactionnel visé** (inspiration, jamais reproduction) : *Multifunctional Cosmetics*,
   Schueller & Romanowski, Informa Healthcare, 2002 (collection *Cosmetic Science and Technology*) —
   chapitres d'expert, style rigoureux mais lisible, appuis sur tableaux, schémas et cas, bibliographie
   en fin de chapitre. Référence interne de calibrage : le guide général FR/FA déjà publié
   (chapitres de 5–13 Ko, sections numérotées `## ۳-۱`, encadré « خلاصه » final).
5. **Conventions du projet** (`AGENTS.md`) : ne jamais inventer de dose, d'étude clinique ou de
   pourcentage dangereux ; toujours préciser plages de pH, températures, compatibilités ioniques et
   tests de stabilité (Challenge Test, BPL/ISO 22716). Appliquer les principes des skills
   `skills/scientific-skills/scientific-writing/SKILL.md` et
   `skills/scientific-skills/scientific-critical-thinking/SKILL.md`.
6. **Typographie persane** : virgule `،`, point-virgule `؛`, point d'interrogation `؟` ;
   chiffres persans (۰-۹) dans le corps de texte, chiffres latins dans les formules chimiques,
   les unités et les tableaux de données techniques lorsque c'est plus lisible.

---

## 4. Structure obligatoire de chaque ouvrage

Dans l'ordre :

1. **Couverture** — titre pertinent, sous-titre éventuel, illustration de qualité
   (laboratoire / produit / schéma éditorial).
2. **Page de titre + informations éditoriales** — auteur, collection, année, mention
   « نسخهٔ فارسی / édition persane ».
3. **Table des matières détaillée** — jusqu'aux sous-sections.
4. **Préface / introduction générale** — enjeux, public visé, posture scientifique, limites.
5. **Chapitres** progressifs, sous-sections hiérarchisées et numérotées de façon cohérente
   (`# فصل ۳ — …`, `## ۳-۱ …`, `### …`).
6. **Explications scientifiques, exemples pratiques, études de cas** intégrés au fil du texte.
7. **Tableaux, schémas et illustrations** intégrés dans les chapitres (voir §7).
8. **Conclusion générale** — synthèse, limites, perspectives.
9. **Glossaire** — termes scientifiques et techniques (persan + équivalent INCI/anglais).
10. **Bibliographie** — sources fiables, vérifiables, récentes (DOI/éditeur quand disponible),
    plus **une section de références par chapitre** en fin de chapitre.

---

## 5. Longueur et répartition des pages

- Cible : **100 à 150 pages** par ouvrage, chapitres de **10 à 15 pages** (ajustement selon la
  complexité).
- **Barème de conversion adopté** (calibré sur le guide général FR/FA : 23 162 mots ≈ 75 pages) :
  **1 page A4 ≈ 300–320 mots** en persan (Vazirmatn 11–11,5 pt, interligne 1,8, marges 20–22 mm,
  avec environ un tiers de pages allégées par tableaux/figures).
  → Chapitre de 10–15 pages ≈ **3 000–4 800 mots** (≈ 20–30 Ko UTF-8).
  → Ouvrage de 100–150 pages ≈ **31 000–46 500 mots** (≈ 210–320 Ko UTF-8).
- Le **plan de répartition « chapitre → pages prévues »** est produit *avant* la rédaction
  (§9, étape 4) et joint au livrable de structure ; les écarts constatés en fin de rédaction sont
  documentés dans `NOTES.md` du livre.
- **Contrôle de pagination** : `python3 scripts/compte-pages-mots.py content/livres/<slug> --detail`
  (mots ÷ ۳۱۰ + ۰٫۲۵ page par tableau + ۰٫۳۵ page par illustration). Calibrage vérifié sur le
  guide général FR/FA : ۲۳ ۱۶۲ mots ≈ ۸۰ pages, conforme à son objectif déclaré.

---

## 6. Choix des sujets

Sélectionner les sujets selon :

- les besoins réels des formulateurs et professionnels ;
- les évolutions scientifiques et technologiques récentes (**vérifiées** dans des sources à jour
  avant publication) ;
- les tendances du marché cosmétique — marché iranien : soins de la peau 40–50 % de la valeur,
  maquillage 20–28 %, capillaire 15–22 % ; forte demande solaire, dermocosmétique, niacinamide,
  vitamine C, rétinoïdes ; essor du naturel/halal et du *grooming* masculin
  (sources : Statista, IndexBox — voir `PLAN-50-LIVRES.md`) ;
- les matières premières innovantes ;
- les problématiques de stabilité, conservation, sécurité et compatibilité ;
- les procédés de fabrication et techniques de contrôle qualité ;
- les exigences réglementaires applicables (ISO 22716, ISO 11930, cadre iranien IFDA/ISIRI, UE) ;
- l'écoconception, la durabilité et les nouveaux formats.

**Anti-doublon obligatoire** : consulter `CARTE-DUPLICATION-CONTENUS.md` et vérifier, sujet par sujet,
ce qui est déjà traité par les livres publiés, les brouillons persans, les 113 articles de blog et les
31 cours. Le nouveau livre doit combler une **zone blanche** et le justifier dans son `00-plan.md`.

**Trois niveaux à distinguer explicitement dans le texte :**
(a) **science établie**, (b) **innovation émergente**, (c) **tendance commerciale**.
Tout sujet présenté comme « récent / tendance » est étayé par une source **datée et fiable** ;
toute allégation commerciale d'un fournisseur est signalée comme telle.

---

## 7. Illustrations et qualité visuelle

Les images servent la compréhension, jamais la décoration.

- **Photographies réalistes de qualité** : laboratoires de formulation, matériel, étapes de
  préparation et de fabrication.
- **Schémas scientifiques et techniques en SVG** (priorité) : structures d'émulsion, mécanismes,
  cinétiques, familles de filtres, spectres, protocoles de mesure, diagrammes de procédé.
- **Tableaux et représentations comparatives** : matières premières, procédés, propriétés, normes.
- Chaque illustration : **pertinente au chapitre**, **légende explicative** (persan), intégration
  harmonieuse à la mise en page.

**Conventions techniques du dépôt :**

```
content/livres/<slug>/
├── meta.json                 # titre, auteur, chapitres, objectifPages, statut
├── 00-plan.md                # structure validée (§9 étape 4)
├── NOTES.md                  # avancement, points ouverts, écarts de pagination
├── chapitres/00-pishgoftar.md … NN-*.md
├── images/
│   ├── couverture/couverture.jpg
│   ├── svg/*.svg             # libellés en persan, palette pine/brass, <title> en persan
│   └── photos/*.jpg
├── exports/<slug>.pdf        # généré, non versionné si lourd
└── livre.html                # généré par scripts/build-livre.py
```

- Référence d'image dans le Markdown : `![légende persane](../images/svg/fichier.svg)`.
- SVG : `font-family="Vazirmatn, Tahoma, 'Noto Naskh Arabic', 'DejaVu Sans', sans-serif"`,
  `direction="rtl"` sur les textes, `viewBox` fixe, couleurs issues de la palette du site.
- **Droits** : images originales, générées pour le projet, ou libres de droits (source citée dans
  `NOTES.md`). Aucune image commerciale de fournisseur, aucun visuel de banque d'images sans licence.
- Les illustrations sont exactes scientifiquement, lisibles en niveaux de gris à l'impression, et
  cohérentes de style d'un bout à l'autre de l'ouvrage.

---

## 8. Exigences déontologiques et scientifiques

- **Vérifiabilité** : toute affirmation chiffrée, toute allégation d'efficacité ou tout résultat
  repose sur une source fiable et citée (norme, règlement, opinion d'un comité scientifique, article
  à comité de lecture, documentation officielle du fabricant de matière première — dans ce dernier cas,
  identifiée comme telle).
- **Aucune invention** de donnée, dose, pourcentage ou étude.
- **Sécurité** : signaler les précautions (manipulation de soude, poudres nanométriques et inhalation,
  pH, conservateurs, allergènes) et les cadres réglementaires.
- **Transparence** : marquer la frontière science établie / émergent / marketing, par un encadré
  ou une mention explicite du niveau de preuve.
- **Pas de promesse médicale** : un cosmétique ne traite pas une pathologie ; renvoyer au dermatologue
  quand c'est le cas.
- **Allégations d'efficacité** : rappeler que SPF, UVA-PF, résistance à l'eau ou toute allégation
  fonctionnelle doivent être **mesurés** selon les normes en vigueur et documentés dans le dossier
  produit ; une mesure « maison » n'autorise pas une allégation.

---

## 9. Méthode de travail (par ouvrage)

1. **Analyser le site** : contenus, public, positionnement (état connu : §0 de ce document).
2. **Examiner le livre de référence** fourni (style, niveau de détail, présentation, pédagogie) pour
   calibrer le format — s'en inspirer, ne jamais copier (voir §3.4).
3. **Identifier les thématiques pertinentes** et éviter les doublons (§5/§6) — mise à jour de
   `CARTE-DUPLICATION-CONTENUS.md`.
4. **Élaborer la proposition de structure** : titre, sous-titre, objectifs pédagogiques, public,
   liste des chapitres, **tableau de répartition des pages**, plan d'illustrations, plan de sources,
   points à vérifier. → **Présentée et validée AVANT toute rédaction** (livrable `00-plan.md`).
5. **Vérifier les faits sensibles** avant d'écrire : normes et leurs éditions en vigueur, plafonds
   réglementaires, opinions des comités scientifiques, données de marché datées.
6. **Rédiger en persan, chapitre par chapitre**, en respectant toutes les exigences (§3, §4, §7, §8)
   et en tenant le budget de pages du §5.
7. **Produire les illustrations** au fil des chapitres (SVG + photos), avec légendes.
8. **Relever les sources** au fil de la rédaction (fin de chapitre + bibliographie générale),
   avec DOI/URL et date de consultation.
9. **Contrôler** chaque chapitre : cohérence scientifique, qualité du persan, références,
   illustrations, longueur.
10. **Assembler et vérifier l'ouvrage** : `python3 scripts/compte-pages-mots.py content/livres/<slug> --detail`
    (pagination), puis `python3 scripts/build-livre.py content/livres/<slug>`
    (nécessite le module Python `markdown`), puis relecture du `livre.html` en RTL.
11. **Committer** à chaque chapitre terminé : `Manuscrit <slug> : chapitre NN`.

---

## 10. Checklist avant finalisation

- [ ] Couverture, page de titre, table des matières, préface, conclusion, glossaire, bibliographie.
- [ ] 100–150 pages ; chapitres de 10–15 pages ; répartition planifiée **au préalable** (tableau §9.4).
- [ ] Persan scientifique correct, naturel, professionnel ; termes INCI en latin entre parenthèses.
- [ ] Progression pédagogique fondamentaux → avancé ; sous-sections hiérarchisées et numérotées.
- [ ] Exemples pratiques et études de cas inclus quand pertinent.
- [ ] Tableaux, schémas SVG et photos de laboratoire présents et **légendés**.
- [ ] Distinction explicite science établie / innovation émergente / tendance commerciale.
- [ ] Aucune donnée inventée ; sources fiables, datées et citées.
- [ ] Aucun doublon avec les contenus existants du site (vérifié dans la carte anti-doublon).
- [ ] Structure validée avant rédaction (§9, étape 4) ; points à vérifier soldés ou signalés.
- [ ] Notes de sécurité présentes (pH, températures, compatibilités, challenge test, BPL).
- [ ] `meta.json` à jour (`statut`, `avancement`, `objectifPages`) et `NOTES.md` honnête.

---

## Annexe A — Paramètres à renseigner avant chaque génération

| Paramètre | Description | Exemple |
|---|---|---|
| `{{SUJET}}` | Sujet du livre (issu du PLAN-50 ou validé par l'auteur) | ضدآفتاب و فرمولاسیون SPF |
| `{{TITRE_FA}}` | Titre persan définitif | ضدآفتاب و فرمولاسیون SPF برای اقلیم ایران |
| `{{SOUS_TITRE_FA}}` | Sous-titre persan | شیمی فیلترها، روش‌های سنجش و طراحی فرمول |
| `{{SLUG}}` | Identifiant de dossier (latin, sans accent) | `zad-aftab-spf-fa` |
| `{{NB_PAGES}}` | Nombre de pages visé (100–150) | ۱۴۶ |
| `{{NB_CHAPITRES}}` | Nombre de chapitres | ۱۱ |
| `{{PUBLIC}}` | Public prioritaire | formulateurs + QC |
| `{{NIVEAU}}` | مقدماتی / متوسط / پیشرفته | متوسط تا پیشرفته |
| `{{PLAN_SOURCE}}` | Références principales à mobiliser | ISO 24444, 1223/2009 Annexe VI, SCCS |
| `{{ILLUSTRATIONS}}` | Nombre et types d'illustrations prévus | ۲۴ SVG + ۸ عکس |
| `{{AUTEUR}}` | Signature éditoriale | دکتر آریا مرادخانی |
| `{{LIVRE_EXISTANT_CHEVAUCHE}}`| Contenus proches à ne pas répéter | ch. ۱۱ guide général, ۵ مقاله بلاگ |

## Annexe B — Gabarit de `meta.json` (livre persan)

```json
{
  "slug": "zad-aftab-spf-fa",
  "titre": "…",
  "sousTitre": "…",
  "auteur": "دکتر آریا مرادخانی",
  "auteurTitre": "داروساز، متخصص لوازم آرایشی و بهداشتی",
  "langue": "fa",
  "edition": "نسخه اول",
  "statut": "برنامه — در انتظار تأیید",
  "cible": "…",
  "objectifPages": "۱۳۵ تا ۱۵۰ صفحه",
  "protection": { "filigrane": true, "accesProtege": true },
  "chapitres": ["chapitres/00-pishgoftar.md", "…"],
  "avancement": { "redige": [], "a_completer": [] },
  "notesImages": "…"
}
```

## Annexe C — Sources normatives de référence (vérifiées le 2026-10-13)

À réutiliser comme socle de départ ; **toujours revérifier l'édition en vigueur** au moment de la
rédaction, puis citer avec l'année et, si possible, le lien officiel.

| Référence | Objet |
|---|---|
| ISO 24444:2019 (+ AMD 1:2022) | Détermination *in vivo* du SPF (méthode de référence) |
| ISO 24443:2021 | Détermination *in vitro* de la protection UVA (UVA-PF) |
| ISO 24442:2022 | Détermination *in vivo* de la protection UVA |
| ISO 23675:2024 | SPF *in vitro* (transmittance, plaques PMMA) |
| ISO 23698:2024 | Méthode hybride *in vivo/in vitro* (HDRS) |
| ISO 16217:2020 / ISO 18861:2020 | Immersion dans l'eau / pourcentage de résistance à l'eau |
| ISO 11930 | Efficacité de la protection antimicrobienne (challenge test) |
| ISO 22716 | Bonnes pratiques de fabrication (BPL cosmétiques) |
| ISO 17516 | Limites microbiologiques |
| Règlement (CE) n° 1223/2009 | Cadre européen ; Annexe VI = liste positive des filtres UV, plafonds et conditions |
| Règlement (UE) 2022/1176 | Nouvelles limites Benzophenone-3 (6 % visage/mains/lèvres, 2,2 % corps) et Octocrylene (9 % sprays à propulseur, 10 % autres) |
| Règlement (UE) 2022/2195 | Homosalate limité aux produits visage (crème et spray à pompe) à 7,34 % ; HAA299 ajouté à 10 % |
| Recommandation 2006/647/CE | Allégations des produits solaires : ratio UVA ≥ 1/3 du SPF, longueur d'onde critique ≥ 370 nm |
| Opinions SCCS | Sécurité des filtres (ZnO, TiO2 nano, homosalate, BP-3, octocrylène…) — citer la référence `SCCS/xxxx/xx` et la date |
| FDA — *Proposed Order* OTC000008 (24 sept. 2021) | Cadre américain : ZnO et TiO2 GRASE ; MUsT ; pas d'ordonnance finalisée à ce jour |
| Cosmetics Europe | Lignes directrices (résistance à l'eau, allégations, évaluation de l'efficacité) |
| IFDA / ISIRI | Registre iranien : code IRC, dossier technique, essais fonctionnels (dont SPF) dans les laboratoires de référence agréés |

## Annexe D — Skills internes à consulter

`skills/scientific-skills/scientific-writing`, `scientific-critical-thinking`,
`analytical-method-validation`, `iso-standards-readiness`, `experimental-design`,
`literature-review` ; côté éditorial/SEO : `skills/marketing-skills/content-strategy`,
`skills/claude-seo/seo-content` (E-E-A-T, contenu YMYL) ; côté UI : voir `AGENTS.md`.
