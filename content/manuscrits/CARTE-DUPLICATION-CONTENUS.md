# Carte anti-doublon des contenus — collection de livres persans

> **Rôle de ce document** : application des étapes 1 à 3 de la méthode du prompt maître
> (`PROMPT-MAITRE-LIVRES.md` §9). Il recense ce qui existe déjà sur la plateforme, identifie les
> **zones blanches**, et classe les prochains sujets de livre. À mettre à jour à chaque nouvel
> ouvrage ou vague d'articles.
>
> Inventaire réalisé le **2026-10-13** par comptage direct sur le dépôt
> (`data/books.json`, `data/articles.json`, `data/courses.json`, `content/livres/`, `content/books/`).

---

## 1. Inventaire des contenus existants

### 1.1 Livres publiés (boutique, en anglais — `data/books.json`)

| Livre | Pages | Ce qu'il couvre réellement |
|---|---:|---|
| Complete Guide to Cosmetic Formulation | 212 | Méthode générale : brief produit → formule → procédé → stabilité. Études de cas crème/sérum/shampooing/baume |
| Handmade Soap Making | 168 | Saponification, calcul de soude, surgras, procédés froid/chaud, 15 erreurs, IFRA |
| Stable Emulsions Lab Notebook | 124 | HLB, choix d'émulsifiant, conduite des phases, 8 études de cas d'émulsions instables |

### 1.2 Manuscrits persans (hors boutique, en cours)

| Dossier | Contenu | Mots | État |
|---|---|---:|---|
| `content/livres/formulation-cosmetique-fa/` | Guide général **31 chapitres** (FR traduit en partie en fa) | 23 162 | Avant-propos + ch. 1–3 en fa ; ch. 3–30 restent en FR |
| `content/livres/formulation-cosmetique/` | Même guide, version FR complète | ≈ 190 000 car. | Référence de style et de calibrage |
| `content/livres/niacinamide-fa/` | Actif niacinamide (9 chapitres, ~8 000 mots) | ~8 000 | Première version, à enrichir (preuves, références, SVG) |
| `content/livres/vitamine-c-fa/` | Vitamine C stabilisée (10 chapitres, ~9 000 mots) | ~9 000 | Première version, à enrichir |

**Chapitres-clés du guide général** (à ne pas réécrire, à ne pas dupliquer) :
ch. 3 physicochimie (tensioactifs, HLB, émulsions, rhéologie) · ch. 5 actifs · ch. 6 conservation ·
ch. 8 techniques de fabrication · ch. 9 labo → industrie · ch. 10 soins visage/corps ·
**ch. 11 protection solaire (≈ 1 800 mots seulement)** · ch. 12 capillaire · ch. 13 hygiène corporelle ·
ch. 14 maquillage · ch. 15 bucco-dentaire · ch. 16 naturalité · ch. 17 microbiome ·
ch. 18 formules solides · ch. 20 emballage/écoconception · ch. 21 stabilité & QC ·
ch. 22 sécurité & réglementation UE · ch. 23 étiquetage INCI · ch. 24 études de cas ·
ch. 25–29 fiches, procédures, sensoriel, BPL, exercices · ch. 30 glossaire/bibliographie.

### 1.3 Blog — 113 articles scientifiques (`data/articles.json`)

| Catégorie | Nb | Exemples représentatifs |
|---|---:|---|
| درموکازمتیک و مواد فعال | 39 | rétinoïdes, AHA/BHA/PHA, dépigmentants, anti-acné, anti-âge 2026, PDRN/exosomes |
| پیش‌فرمولاسیون و مواد اولیه | 26 | humectants, lipides 3:1:1, cires, rhéologie, chélateurs, solvants, biopolymères, waterless |
| علوم مو و سورفکتانت‌ها | 16 | shampoings sans sulfate, conditionneurs, bond builders, cuir chevelu, eau dure en Iran |
| امولسیون‌ها و گالنیک | 12 | rupture d'émulsion, HLB, LGN, W/O, HIPE, Pickering, micro/nano-émulsions, froid |
| کنترل کیفیت و ارزیابی بالینی | 12 | Challenge test ISO 11930, stabilité accélérée, biométrie, scale-up, ISO 22716, IFDA/PIF, QDA |
| صابون‌سازی و شیمی قلیایی | 8 | SAP, cold/hot process, fragrances en milieu alcalin, savons iraniens, rasage |

**Articles touchant déjà au solaire (6)** : formulation minérale/hybride (SPF 50+/UVA-PF) ·
filtres organiques de nouvelle génération (BEMT, MBBT, DHHB, EHT) · solaires teintés & lumière
visible/HEV · émulsions W/Si et solaires fluides · gels et émulsions after-sun · ectoïne (UV/urban).
→ Couverture **formulation** correcte, mais **aucune** couverture des méthodes de mesure, des normes,
de la réglementation des filtres, de la résistance à l'eau, de la photostabilité mesurée ni du pilotage
industriel d'un produit solaire.

### 1.4 Cours (31) — `data/courses.json`

Parcours liés : `photoprotection-minerale-solaire-spf`, `emulsions-fondamentales-hipe-texture`,
`pre-formulation-design-strategie`, `evaluation-performance-soins-peau-humaine`,
`evaluation-performance-soins-capillaires`, `chimie-fondamentale-saponification-materiel`, etc.
Chaque livre doit être **relié à 1–3 cours** (maillage interne).

### 1.5 Plan éditorial

`PLAN-50-LIVRES.md` : 50 sujets classés (peau 1–20, cheveux 21–28, maquillage 29–35,
plantes/naturel 36–41, science 42–47, business/sécurité 48–50).
**Déjà partiellement consommés** : #1 niacinamide et #2 vitamine C (brouillons fa existants).

---

## 2. Zones blanches (ce qu'aucun contenu ne traite en profondeur)

| Zone blanche | Contenus adjacents existants | Potentiel |
|---|---|---|
| **Métrologie & normes solaires** : ISO 24444/24443/24442/23675/23698, ISO 16217/18861, UVA-PF, longueur d'onde critique, protocoles de résistance à l'eau | 1 cours + 6 articles (formulation seulement), ch. 11 très court | ⭐⭐⭐ |
| **Photostabilité mesurée** (spectres avant/après irradiation, dosage HPLC des filtres, boosters) | mention « پایداری نوری » sans méthode | ⭐⭐⭐ |
| **Conservateurs : référence complète** (chimie, Annexe V, ISO 11930 interprété, systèmes auto-conservés, activité de l'eau, hygiène de l'eau) | 4 articles + ch. 6 (≈ 1 900 mots) + ch. 21 | ⭐⭐⭐ |
| **Dossier réglementaire iranien** (code IRC, IFDA, exigences d'essais, étiquetage fa, PIF, claims) | 1 article + ch. 22 (cadre UE) | ⭐⭐⭐ |
| **Maquillage / science de la couleur** (pigments, dispersion, fond de teint, mascara, rouges à lèvres, tenue) | ch. 14 (≈ 1 600 mots), 1–2 articles | ⭐⭐ |
| **Analyse instrumentale de contrôle** (HPLC/UV-Vis des actifs et filtres, rhéologie, texture, microscopic) | 1 article rhéologie, 1 article QDA, ch. 21 | ⭐⭐ |
| **Sprays & aérosols** (formulation, buses, propulseurs, remplissage, inhalation) | aucun contenu dédié | ⭐⭐ |
| **Bucco-dentaire** | ch. 15 (≈ 1 700 mots) | ⭐⭐ |
| **Parfumerie & IFRA** (hors savon) | 1 article (fragrance-free) + livre savon | ⭐⭐ |
| **Halal, export, biotech d'ingrédients, durabilité solaire** | épars | ⭐⭐ |

---

## 3. Candidats « prochain livre » — verdict anti-doublon

| Plan # | Sujet | Doublons à maîtriser | Valeur ajoutée d'un livre | Verdict |
|---|---|---|---|---|
| **#3** | **ضدآفتاب و فرمولاسیون SPF برای اقلیم ایران** | ch. 11 du guide ; 6 articles (formulation minérale, filtres nouvelle génération, teintés/HEV, W/Si, after-sun, ectoïne) ; cours `photoprotection-…` | Normes et méthodes de mesure, photostabilité mesurée, résistance à l'eau/transpiration, architecture de formule par véhicule (dont sprays et sticks), QC/pilotage industriel, réglementation des filtres et des allégations, données d'exposition iraniennes, atelier de 5 formules | **Recommandé (n°1)** |
| **#43** | نگهدارنده‌ها: انتخاب، غلظت و ایمنی | 4 articles (systèmes, challenge test, murope, hurdle) ; ch. 6 et 21 | Référence complète : mécanismes moléculaires, spectre d'activité, Annexes V, protocole ISO 11930 pas à pas et interprétation, cartographie des incompatibilités, auto-conservation, hygiène de l'eau, cas d'échec | **Recommandé (n°2)** |
| **#48** | الزامات ثبت محصول (IFDA/IRC, dossier produit) | 1 article (IFDA/PIF), ch. 22–23 | Guide opérationnel : constitution du dossier, essais exigés, étiquetage fa, allégations, import vs production locale, calendrier et coûts, modèle de PIF | Recommandé (n°3) — exige une **vérification documentaire** la plus fraîche (textes officiels) |
| #47 | تولید کوچک‌مقیاس: از فرمول آزمایشگاهی تا محصول | 1 article scale-up, 1 article coût, ch. 9 et 28 | Ingénierie pratique (cuves, agitation, vide, remplissage), batch record, QC par étape, choix d'un façonnier | Fort, mais recoupe le guide + #48 |
| #44 | pH در محصولات مراقبتی | aspects dispersés (3 articles) | Profondeur réelle mais volume insuffisant pour 100–150 p. seul | À fusionner avec #43 ou #42 |
| #5 / #4 | آکنه / رتینوئیدها | 2 articles détaillés + ch. 5 | Public consommateur surtout ; recoupe les brouillons d'actifs | Repousser |
| #29 / #33 | کرم پودر / آرایش ضدآب | ch. 14 seul | Bonne zone blanche, marché maquillage 20–28 % | Candidat n°4 |

---

## 4. Règles opérationnelles anti-doublon

1. Avant d'écrire, lister dans `00-plan.md` du livre les contenus adjacents et **la façon dont le livre
   va plus loin** (méthode, mesure, réglementation, pilotage) — jamais une reformulation.
2. Un article de blog peut être **cité et prolongé** (lien interne), pas recopié ; si un chapitre
   reprend un sujet déjà traité, la valeur ajoutée doit être visible (données, normes, cas chiffrés).
3. Le guide général reste la référence panoramique : un livre spécialisé ne réexplique pas
   les notions de base (HLB, tensioactifs, types d'émulsion) au-delà d'un rappel de 1–2 paragraphes
   avec renvoi au chapitre concerné.
4. Les brouillons `niacinamide-fa` et `vitamine-c-fa` doivent être **enrichis** (références datées,
   SVG, allégations étayées) plutôt que dupliqués par un nouveau livre d'actif.
5. Après publication d'un livre, mettre à jour ce document : ligne « contenus existants » +
   retrait de la zone blanche correspondante.
