# Avancement du chantier « 21 pages par heure » + présentations

## 1. Ce qui est mesuré dans le dépôt d'origine

| Indicateur | Valeur |
|---|---|
| Parties au total (FR) | 216 |
| Formations | 31 |
| Volume actuel des scripts FR | 342 502 mots |
| Durée cumulée déclarée ou reconstituée | 298,5 h |
| Volume cible à 342 mots/page (21 p/h) | 2 149 212 mots |
| Volume à écrire | ≈ 1 806 710 mots |
| Facteur d'expansion moyen | × 6,3 |

Projection : 21 pages par heure × 298,5 h ≈ **6 270 pages**, soit environ 2,15 millions de mots.

## 2. Standard typographique retenu

Voir `STANDARD-PAGES.md`. Georgia 11 pt, interligne 1,5, marges 2,5 cm, Letter.
Base : **342 mots par page**, c'est-à-dire 21 pages pour 7 200 mots (1 h).

## 3. Livré dans cet incrément

### Formation 01 — Partie 01 (1 h 15 → 26 pages cibles)
- **23,0 pages** (7 857 mots) : `enrichi-21p/Formation-01/FR/F01-Partie-01-Brief-QTPP-CQA-Specifications-FR.docx`
- Contenu ajouté : statut exact des textes ICH, chaîne QbD, matrice de criticité I×P×D,
  FMEA commentée, CMA/CPP, méthode TEWL et rhéologie, calcul de marge de sécurité
  déroulé en 4 étapes sur deux jeux d'hypothèses, critères ISO 11930 A/B, coût matière
  chiffré, transfert d'échelle, atelier, 10 pièges, 10 questions, glossaire, 17 références.
- **Présentation** : `presentations/Formation-01-Partie-01-Du-brief-au-profil-qualite.pptx`
  — 37 diapositives, 8 figures scientifiques, notes de présentateur.

### Formation 01 — Partie 02 (1 h 15 → 26 pages cibles)
- **21,2 pages** (7 255 mots) : `enrichi-21p/Formation-01/FR/F01-Partie-02-Vocabulaire-INCI-CAS-CoA-TDS-SDS-FR.docx`
- Contenu ajouté : quatre identités, limites de l'INCI et du CAS, matière livrée contre
  matière active, calculs de prémélange vérifiés, overage encadré, lecture critique du CoA,
  TDS et SDS, grille de réconciliation, densité et dosage volumétrique, spécification
  d'achat, cas complet de substitution de grade, fiche de matière en 12 rubriques, archivage.

## 4. Outils créés (réutilisables pour les 214 parties restantes)

| Outil | Fonction |
|---|---|
| `outils/build_docx.py` | Markdown → DOCX paginé selon le standard, comptage de pages |
| `outils/figures_f01.py` | Figures scientifiques SVG + PNG 300 dpi |
| `outils/build_pptx.py` | Description JSON → PPTX 16:9 (7 gabarits, notes orateur, fusion de decks) |
| `outils/check_pptx.py` | Contrôle géométrique : détecte les débordements de texte |
| `plan.json` | Durée, cible en mots et en pages, écart, pour chacune des 216 parties |

### Formation 01 — parties 02 à 08 (1 h 15 chacune → 26 pages cibles)

| Partie | Sujet | Pages | Mots | État |
|---|---|---|---|---|
| 02 | Vocabulaire INCI / CAS / CoA / TDS / SDS | 21,2 | 7 439 | livré |
| 03 | Familles fonctionnelles, phases et rôles | 22,1 | 7 951 | livré (reconstruit avec sections 22–26) |
| 04 | Matrice d'incompatibilités et interactions | 21,3 | 7 619 | livré (33 sections) |
| 05 | Tableau de formule, bilan, pesée, mise à l'échelle | 21,1 | 7 770 | livré (32 sections) |
| 06 | Méthode de fabrication : température, cisaillement, refroidissement | 21,3 | 7 725 | livré (28 sections) |
| 07 | Évaluation initiale : apparence, pH, viscosité, stress | 21,1 | 7 767 | livré (32 sections) |
| 08 | Documentation, données, BPL, dossier de lot | 21,0 | 7 607 | livré (34 sections) |

Tous les fichiers sont dans `enrichi-21p/Formation-01/FR/`. Les sources Markdown sont dans
`sources/Formation-01/F01-Partie-0N-FR.md`.

### Présentation de la Formation 01

`presentations/Formation-01-Pre-formulation-et-strategie-design.pptx` :
**126 diapositives**, 2,5 Mo, 0 alerte géométrique, **20 images**, **38 tableaux**,
**126 diapositives avec notes d'orateur**, ≈ 6 100 mots à l'écran.

Assemblage automatique par la clé `decks` de `build_pptx.py` : chaque partie possède son
descripteur `F01-Partie-0N-deck.json`, la fusion est décrite dans `F01-deck.json`.
Les 8 figures de la partie 01 sont complétées par 7 figures nouvelles
(`09-hlb-fonctions`, `10-ostwald`, `11-changement-echelle`, `12-refroidissement`,
`13-plan-stabilite`, `14-pyramide-documentaire`, `15-arrhenius`, en SVG et PNG 300 dpi)
et par 2 photos photoréalistes supplémentaires (`f01-balance-precision`,
`f01-enceinte-stabilite`).

### Corrections de sourçage apportées

- Le point de l'annexe I du règlement (CE) 1223/2009 relatif à la stabilité est le
  **point 2 de la partie A** (« caractéristiques physico-chimiques et stabilité »),
  et non le point 5 ; les renvois des parties 06 et 07 ont été corrigés.
- Le contenu du dossier d'information produit est cité d'après l'**article 11, paragraphe 2**
  (a à e), avec la durée de conservation de l'article 11, paragraphe 1 (dix ans).

## 5. Reste à faire

- Formations 02 à 31 : 208 parties (la Formation 01 est complète en FR, texte et présentation).
- Décision à prendre : FR seul (208 parties) ou FR + FA (416 parties) pour la suite.
- Traduction persane des parties enrichies (les 216 fichiers FA sont à parité).
- Présentation unique par formation (assemblage automatique des decks de parties).

## 7. État au 25 octobre 2026 (Formation 02 terminée)

### Textes enrichis à 21 pages par heure

| Formation | Partie | FR | FA | Pages FR / FA |
|---|---|---|---|---|
| 02 | P01 Physiologie | livré | livré | 21,1 / 21,0 |
| 02 | P02 Banque de molécules | livré | livré | 21,7 / 20,8 |
| 02 | P03 Sérum 500 g | livré | livré | 21,0 / 20,8 |
| 02 | P04 Performance et dépannage | livré | livré | 20,6 / 20,6 |

Les quatre parties se lisent séparément et forment un parcours continu :
comprendre la barrière, choisir les molécules, construire et documenter le produit,
mesurer et diagnostiquer.

### Présentation

Deux versions, contenu identique : `Formation-02-Hydratation-et-humectants.pptx` (FR) et
`Formation-02-Hydratation-et-humectants-FA.pptx` (FA, RTL). Chacune compte **88 diapositives**,
4 parties, 0 alerte de débordement (`check_pptx.py`), 6 figures nouvelles
(`f02-cinetique-hydratation`, `f02-humectants-positionnement`, `f02-quatre-signaux`,
`f02-arbre-diagnostic`, `f02-cout-matiere`, `f02-fraction-libre`) et 3 photos
photoréalistes (`f02-flacon-serum`, `f02-texture-serum`, `f02-mesure-corneometrie`).

### Outils

- `outils/figures_f02.py` : génération des 6 figures (PNG 200 dpi + SVG).
- `outils/decks_f02_p1.py` à `p4.py` : construction des decks de parties.
- `build_pptx.py` accepte `headers` comme synonyme de `head`, résout les chemins des decks
  fusionnés par rapport au fichier maître, et gère le mode `rtl` (paragraphes bidirectionnels
  alignés à droite, police Tahoma, colonnes de tableau inversées, pagination en chiffres persans).
- `outils/decks_f02_fa_p1.py` à `p4.py` : decks persans, fusionnés par `F02-deck-FA.json`.

### Reste à faire

- Présentation persane de la Formation 02 : livrée (`Formation-02-Hydratation-et-humectants-FA.pptx`, 88 diapositives, RTL, Tahoma, tableaux inversés, pagination en chiffres persans, 0 alerte).
- Formations 03 à 31 : 204 parties (Formation 03 : 4 × 42 pages ; Formation 04 : 4 × 63 pages).

## 6. Règle de sourçage appliquée

Chaque valeur quantitative est soit référencée (DOI, PMID, norme ISO, texte réglementaire),
soit explicitement marquée comme exemple pédagogique. Aucune dose, aucun seuil et aucune
allégation clinique n'est avancé sans référence vérifiable.

## 7. Formation 03 — état au 26/10/2026

| Partie | FR | FA | DOCX |
|---|---|---|---|
| 01 — Comprendre les émollients et mesurer l'étalement | 41,2 p. | 41,9 p. | livrés |
| 02 — Choisir et qualifier trois émollients clés | 42,1 p. | 41,7 p. | livrés |
| 03 — Huiles végétales insaturées et oxydation | 41,5 p. | 42,0 p. | livrés |
| 04 — Beurres et matières structurantes | 42,1 p. | 41,9 p. | livrés |

Sources : `sources/Formation-03/F03-Partie-0N-{FR,FA}.md` ; sorties :
`enrichi-21p/Formation-03/{FR,FA}/`. Pagination FR = 342 mots/page ; FA = 2 600 caractères/page.

### Présentations de la Formation 03

| Élément | Contenu |
|---|---|
| Figures | `outils/figures_f03.py` → 9 figures PNG 200 dpi + SVG dans `assets/figures/` : profils de fusion, réseau cristallin, polymorphisme (Wille & Lutton 1966), eutectique, arbre de diagnostic, échelle des mesures, cascade d'étalement, trois émollients, cinétique d'oxydation |
| Photos | 4 visuels photoréalistes dans `assets/photos/` : `f03-karite-brut`, `f03-cacao-cire`, `f03-sticks-baumes`, `f03-penetrometrie` |
| Decks de parties | `sources/Formation-03/F03-Partie-0N-deck.json` (FR) et `F03-Partie-0N-FA-deck.json` (FA) |
| Fusion | `sources/Formation-03/F03-deck.json` (FR) et `F03-deck-FA.json` (FA, `rtl: true`) |
| Sorties | `presentations/F03-Emollients-huiles-matieres-structurantes-FR.pptx` et `-FA.pptx`, 84 diapositives chacune, 0 alerte |

Les figures marquées « schéma de principe » (profils de fusion, eutectique, cinétique d'oxydation)
portent une mention explicite : l'allure est qualitative et les courbes ne sont pas des données mesurées.
Les scores comparatifs des trois émollients sont des repères pédagogiques, signalés comme tels.

## 8. Formation 04 — état au 26/10/2026

| Partie | FR | FA | DOCX | Deck |
|---|---|---|---|---|
| 01 — Architecture lipidique de la couche cornée | 62,6 p. (25 130 mots sources) | 62,9 p. (163 445 car.) | livrés | à faire |
| 02 — Céramides, phytosphingosine, matières premières | 63,3 p. (23 009 mots sources) | 62,9 p. (163 470 car.) | livrés | — |
| 03 — Cholestérol, phytostérols, proportions molaires | 62,8 p. (22 227 mots sources) | 62,8 p. (163 171 car.) | livrés | — |
| 04 — Atelier comparatif, stabilité, TEWL, allégations | 62,7 p. (24 078 mots sources) | 62,9 p. (163 438 car.) | livrés | à faire |

Sources : `sources/Formation-04/F04-Partie-0N-{FR,FA}.md` ; sorties :
`enrichi-21p/Formation-04/{FR,FA}/`. Pagination FR = 342 mots/page ; FA = 2 600 caractères/page.

### Formation 04 — Partie 01, contenu livré

- **FR** : 60 sections. Socle structural (quatre étages, corps lamellaires, enveloppe cornée,
  cornéodesmosomes, modèle brique-mortier et ses limites, trois familles lipidiques, nomenclature
  ABC, phases 6 nm / 13 nm, rapports 1:1:1 et 3:1:1, calcul molaire chiffré, trois niveaux de preuve,
  TEWL/hydratation, modèles, vieillissement, dermatite atopique et Chamlin 2002, surfactants).
  Ajouts d'ingénierie pédagogique : cadre réglementaire (1223/2009, 655/2013, annexe I, ISO 22716),
  coût et approvisionnement, documentation, plan de séance 3 h, exercices 1→12, FAQ, glossaire,
  note de méthode, synthèse, transition, plan de 43 diapositives, 20 questions de contrôle,
  15 erreurs, 6 cas, questions de direction, travail fournisseur, 3 protocoles, cas long,
  méthodes de composition (stripping, biopsie, LC-MS), lecture d'un thermogramme, FAQ marketing,
  points non tranchés par la littérature, 8 tableaux de référence, habitudes de langage, 6 objections.
- **FA** : traduction persane autonome en 90 sections + annexes (glossaire bilingue FR/EN/FA,
  30 questions d'auto-évaluation, protocoles complémentaires, historique de la recherche,
  lecture de trois articles, trois formules détaillées, trois cas supplémentaires, chèk-list
  fournisseur, travaux pratiques 3 h, 12 principes, 20 questions de discussion), 16 références.

### Formation 04 — Partie 03, contenu livré (FR)

- **FR** : 49 chapitres + 8 annexes. Quatre familles chimiques (cholestérol 386,65 ; bêta-sitostérol
  414,71 ; acides gras libres ; triglycérides), huiles végétales et cas du jojoba, huile d'onagre,
  distinction ratio molaire / massique, formule de conversion démontrée et dix calculs refaits
  (1:1:1 → 44,5/29,5/26,0 % ; 3:1:1 → 70,7/15,6/13,7 %), deux niveaux (fraction / formule / effet),
  feuille à six colonnes, atelier, trois protocoles d'incorporation, stabilité, toucher, quatre cas,
  quinze erreurs, FAQ, glossaire, plan de séance 3 h, exercices corrigés, 20 questions de contrôle,
  8 tableaux de référence, céramides végétales et pseudo-céramides, phytostérols (formes, solubilité,
  limites), choix de l'acide gras, chimie du cholestérol (cristallisation, oxystérols, origine),
  organisation lamellaire, mesure de la barrière (TEWL, cornéométrie), lecture critique de Man 1996
  et Chamlin 2002 et Bouwstra 2023, tensioactifs et cristaux liquides, trois formules commentées
  (crème 1:1:1, baume 3:1:1, sérum 1:1:1), réglementation et allégations (1223/2009, 655/2013),
  sécurité, qualité fournisseur, coût et industrialisation, compatibilité et dosage, atelier de
  dépouillement de trois dossiers, neuf fiches pratiques, deux études de cas industrielles,
  unités et pièges de conversion, annexes A→H (formules, fiches de calcul, checklists, références).

### Formation 04 — Partie 03, contenu livré (FA)

- **FA** : 108 sections + 8 annexes + lexique FR/EN/FA. Traduction autonome enrichie : quatre familles
  et leurs pièges, formule de conversion démontrée, deux démonstrations chiffrées (1:1:1 →
  4,454/2,949/2,598 g ; 3:1:1 → 7,067/1,560/1,374 g), feuille à six colonnes remplie, trois protocoles
  d'incorporation, stabilité et cristallisation, toucher, quatre cas, quinze erreurs, FAQ, glossaire,
  plan de séance 3 h, exercices corrigés, 20 questions de contrôle, 8 tableaux de référence, céramides
  végétales, organisation lamellaire, mesure de la barrière, lecture critique de Man 1996 / Chamlin 2002
  / Bouwstra 2023, tensioactifs et cristaux liquides, trois formules commentées, réglementation et
  allégations, sécurité, fournisseurs, coût, compatibilité et dosage, atelier de dépouillement, neuf
  fiches pratiques, deux cas industriels, unités et pièges, plan de 36 diapositives avec notes de
  présentateur, 30 questions ouvertes, 20 QCM corrigés, 15 questions d'entraînement, 8 tableaux de
  conversion prêts.

### Formation 04 — Partie 04, contenu livré (FR)

- **FR** : 90 chapitres + 6 annexes, 73 tableaux. Comparaison interprétable (un seul facteur variable,
  six facteurs à contrôler), plan à trois échantillons (véhicule, A, B, benchmark facultatif), question
  en quatre éléments, fiche de lot, quatre contrôles immédiats (pH triplicats, viscosité mobile/vitesse/
  repos, sensoriel codé), stratégie de stabilité ISO/TR 18811 (4/25/40 °C + cyclage + lumière, témoin,
  critères d'investigation pré-écrits, plan 90 jours), TEWL contextualisée (effet occlusif, conditions,
  protocole pré-spécifié), mesures complémentaires, BPL/BPF et intégrité des données, six critères du
  règlement 655/2013, frontière cosmétique/thérapeutique, trois familles d'allégations, sept allégations
  à éviter avec alternatives, cas de retrait d'allégation, atelier d'une page + grille notée sur 20,
  trois phrases de conclusion modèles, taille d'effet et variabilité, statistiques minimales, douze
  erreurs d'essai, structure de rapport, cas complet (V 14,2→13,8 ; A 14,5→12,4 ; B 14,3→12,1 g/m²/h ;
  séparation de B à 40 °C à 90 j), trois dossiers comparés, répétabilité instrumentale, trois mises en
  situation, plan de 30 diapositives, annexes A→F (protocole modèle, grille, fiche de lot, checklist,
  références, note de version).

Les durées de la Formation 04 (3 h par partie) restent **déduites** du plan (`plan.json`), non confirmées par le commanditaire.

### Formation 04 — Partie 04, contenu livré (FA)

- **FA** : 134 sections + 15 annexes, 116 tableaux. Traduction persane autonome enrichie : comparaison
  interprétable (un seul facteur variable), plan à trois échantillons, question en quatre éléments,
  fiche de lot, quatre contrôles immédiats, stabilité (ISO/TR 18811, plan 90 jours, critères
  d'investigation), TEWL et physique de la mesure (chambre ouverte / fermée, effet occlusif),
  cornéométrie, colorimétrie, biomécanique, imagerie, statistiques (taille d'effet, plans d'expérience),
  zones climatiques, compatibilité emballage, montée en échelle, qualification fournisseurs,
  OOS/OOT, dossiers de preuve par famille d'allégation, méthodes d'analyse des céramides
  (HPTLC, HPLC-CAD, LC-MS), organisation lamellaire (SAXS/WAXS, FTIR, DSC), modèles de diffusion,
  indices cliniques, éthique, lecture critique de Chamlin 2002 et Bouwstra 2023, bibliographie
  (12 sources + 7 textes réglementaires), conversions vérifiées (5 g et 25 g en 1:1:1 et 3:1:1,
  substitution cholestérol → bêta-sitostérol ×1,0726), six tableaux de dépannage, unités,
  check-list d'audit interne, quinze questions réglementaires, bibliothèque de phrases de rapport,
  session de recyclage de 30 min, 20 phrases clés, 20 questions d'examen corrigées.

### Formation 04 — présentation livrée (FR + FA)

Deux fichiers, contenu identique, 84 diapositives chacune :

- `presentations/F04-Lipides-biologiques-et-barriere-cutanee-FR.pptx` (Georgia, pagination latine)
- `presentations/F04-Lipides-biologiques-et-barriere-cutanee-FA.pptx` (Tahoma, RTL, pagination en chiffres persans)

0 alerte de débordement (`check_pptx.py`) sur les deux fichiers ; notes de présentateur sur les 84 diapositives.
Onze figures nouvelles (`outils/figures_f04.py`) : `f04-quatre-etages`, `f04-phases-lamellaires`,
`f04-familles-ceramides`, `f04-un-facteur-variable`, `f04-plan-trois-echantillons`, `f04-protocole-tewl`,
`f04-molaire-massique`, `f04-plan-90-jours`, `f04-cas-comparatif`, `f04-chaine-preuve`,
`f04-familles-allegations` (PNG 200 dpi + SVG). Quatre photos photoréalistes : `f04-melange-lipides`,
`f04-enceinte-pilotage`, `f04-mesure-tewl`, `f04-corneometrie`.

Décks : `outils/decks_f04.py` (FR, 4 parties) et `outils/decks_f04_fa.py` (FA, 4 parties),
agrégateurs `sources/Formation-04/F04-deck.json` et `F04-deck-FA.json`.

## 4 bis. Formation 06 — état au 26 octobre

| Partie | Durée | Cible | Texte FR | Texte FA | DOCX FR | DOCX FA | PPTX FR | PPTX FA |
|---|---|---|---|---|---|---|---|---|
| P01 — Fondamentaux de rhéologie, courbes d'écoulement | 2,25 h | 47 p. | 17 691 mots | 120 155 car. (55 sections + 20 annexes) | 46,9 p. | 46,2 p. | livré (41 diapo) | livré (41 diapo) |
| P02 — Xanthane, sclérotique, HEC : comparaison | 2,25 h | 47 p. | 18 071 mots | 119 910 car. (26 sections + 33 annexes) | 46,6 p. | 46,1 p. | livré (31 diapo) | livré (31 diapo) |
| P03 — Hydratation, dispersion, gel et lotion | 2,25 h | 47 p. | 17 630 mots (26 sections + 26 annexes) | 119 727 car. (26 sections + 20 annexes + 6 ضمیمه) | 46,2 p. | 46,0 p. | livré (34 diapo) | livré (34 diapo) |
| P04 — Comparatif gels, électrolytes, suspension, stabilité | 2,25 h | 47 p. | 17 924 mots (28 sections + 28 annexes) | 119 009 car. (28 sections + 28 annexes + 19 ضمیمه) | 46,3 p. | 45,8 p. | livré (33 diapo) | livré (33 diapo) |

Notes :
- F06 P01 FR : 55 sections (grandeurs, comportements, modèles, unités, température, instrumentation, préconditionnement, erreurs, suspension, concentration, électrolytes, vieillissement, rédaction) + 15 annexes (protocole complet, données simulées, comparatif des méthodes, 12 vérifications, incertitude, 3 cas résolus, unités, 18 exercices corrigés, modèle de rapport, fiche de synthèse, lexique des erreurs) + 3 références normatives et 2 références scientifiques.
- Toutes les valeurs numériques sont soit des ordres de grandeur signalés, soit des données explicitement simulées (loi de puissance K = 10, n = 0,5).
- F06 PPTX : 13 figures créées (outils/figures_f06.py) — trois étapes, cinétique d'hydratation, trois régimes d'agitation, gel contre lotion, refroidissement agité, arbre de défauts, matrice 108, plan de stabilité, coût matière, courbes d'écoulement, loi de puissance, hystérésis, géométries. Decks JSON : F06-Partie-0N-deck.json et -deck-FA.json (rtl), agrégés F06-deck.json / F06-deck-FA.json.
- F06 P04 FA : 28 sections (effet cible et équivalence, matrice 108 mesures, comparatif des 3 familles, interpolation en loi de puissance, indice de sensibilité, 4 pièges, électrolytes, essai sel, pH, températures, suspension et Stokes, éprouvettes, stabilité, microbiologie, essais accélérés 3 températures, seuils, interactions, matrice pondérée, atelier, écarts, 10 erreurs, 3 dossiers, 12 exercices, 20 questions, 10 FAQ, glossaire, synthèse) + 28 annexes persanes (protocole de choix en 5 étapes, données 3 systèmes sur 3 mois, sédimentation, fiche éprouvette, rapport 6 pages, grille, 15 vérifications, 12 situations, lectures, séance 2 h 15, 30 calculs, 8 erreurs de lecture, 3 tableaux, 10 règles, 15 questions, fiche 1 page, 3 profils, rétention, 3 dossiers fautifs, grille 4 niveaux, protocole stabilité, interactions, 30 calculs, 5 protocoles, 20 diagnostics, 10 exercices, 5 indicateurs, plan 4 semaines) + 19 ضمیمه (25 QCM, 15 situations, 40 défauts, 3 études de cas, 10 feuilles, atelier changement d'échelle, lexique, 20 questions, tableaux d'acceptation, synthèse finale, unités, guide formateur, 20 règles, 30 mesurages, liste finale, rédaction du rapport, tableau des essais, revue annuelle, transfert à la production).
- F06 P03 FA : 26 sections (poudre et eau, hydratation, dispersion, gélification, répétabilité, lotion vs gel, 8 étapes de la lotion, changement d'échelle, eau, températures, air occlus, nettoyage, sécurité, 2 ateliers, 12 défauts, feuille de fabrication, 4 contrôles, dossier de lot, 10 erreurs, 3 dossiers, 10 exercices, 18 questions, 10 FAQ, glossaire, synthèse) + 20 annexes (protocole gel 2 kg, données d'hydratation 0→1 440 min, 5 méthodes de dispersion, 12 vérifications, répétabilité, unités, 30 calculs, rapport de fabrication, lexique des défauts, 15 questions ouvertes, lectures, séance 2 h 15, 3 mois après, grille d'évaluation, 25 questions corrigées, 5 protocoles, 5 jeux de données, 25 QCM, 4 études de cas, 12 FAQ, sources, plan 30 jours, 10 points, 15 règles, 30 défauts, mot final) + 6 ضمیمه (15 questions de conception, atelier de diagnostic 3 h, 5 tableaux de décision, liste de contrôle, notes du formateur, index conceptuel). Toutes les valeurs chiffrées sont des ordres de grandeur ou des données simulées explicitement signalées.
- F06 P01 FA : 55 sections + 20 annexes (conversions, 15 calculs résolus, 3 protocoles, 12 diagnostics, 12 situations de travail, lexique, 10 exercices corrigés, 5 séries de données, 6 courbes commentées, contrôle de cohérence, 30 vérifications, 5 fiches de lecture, plan de diffusion, 6 fiches de séance, lettres types, 60 questions/réponses, 15 questions ouvertes, 20 questions à choix, 8 situations d'évaluation) + ressources.

## 9. Prochain lot immédiat

## 4. Formation 05 — état au 26 octobre

| Partie | Durée | Cible | Texte FR | Texte FA | DOCX FR | DOCX FA | PPTX FR | PPTX FA |
|---|---|---|---|---|---|---|---|---|
| P01 — Occlusion, mesure gravimétrique | 2,333 h | 49 p. | 18 552 mots | 126 495 car. | 49,0 p. | 48,7 p. | livré (29 diapo) | livré (29 diapo) |
| P02 — Cires végétales, karité, cristallisation | 2,333 h | 49 p. | 18 563 mots | 126 740 car. | 48,8 p. | 48,7 p. | livré (46 diapo) | livré (46 diapo) |
| P03 — Atelier baumes + crème protectrice | 2,333 h | 49 p. | 18 723 mots | 126 196 car. | 48,6 p. | 48,5 p. | livré (39 diapo) | livré (39 diapo) |

Notes :
- P01 FR : 57 sections + 9 références. P01 FA : 55 sections + 12 annexes (châssis prêts pour l'atelier, feuille de calcul complète, conversions d'unités, liste de contrôle et lettre de transmission, examen final, scénarios de décision, guide de l'intervenant, exercices de réécriture, erreurs numériques, carte de la partie, questions ouvertes).

1. **Formation 06** (9 h, 4 parties × 2,25 h, 21 p./h) : **terminée** — 8 DOCX (FR 46,9 / 46,6 / 46,2 / 46,3 p. ; FA 46,2 / 46,1 / 46,0 / 45,8 p.), 8 decks et 8 PPTX de partie (41, 31, 34, 33 diapos par langue) plus 2 PPTX agrégés « Parcours complet » de 133 diapos (FR + FA), 13 figures F06 (PNG + SVG). Prochain lot : Formation 07 (11 h), 08 (16 h), 09 (8 h).
2. Formation 05 (7 h, 3 parties, 21 p./h) : **terminée** — 3 DOCX FR + 3 DOCX FA (48,5 à 49,0 p.), 3 decks FR + 3 decks FA (29, 46, 39 diapos) et 2 PPTX agrégés (109 diapos, FR + FA).
2. Vérifier les points ouverts : durées déduites (F02, F04, F20, F23, F25→F31), coquille
   « Massses théoriques » dans `F01-Partie-08-deck.json`, « تقکیک » (§49.4 de F04 P01 FA).

## 4 quater. Formation 07 — Protéines, peptides, soin cutané et capillaire (11 h) — état au 26 octobre

8 parties × 1 h 22,5 (1,375 h) → 29 p. / ≈ 9 900 mots par partie (21 p./h).

| Partie | Durée | Cible | Texte FR | Texte FA | DOCX FR | DOCX FA | PPTX FR | PPTX FA |
|---|---|---|---|---|---|---|---|---|
| P01 — Fondations moléculaires et biologiques (acides aminés → peptides, hydrolysats, barrière cutanée, fibre capillaire, règle des 500 Da) | 1,375 h | 29 p. | 9 877 mots (22 sections + 9 annexes) | 75 159 car. / 13 856 mots (26 sections + 17 annexes) | 28,9 p. | 28,9 p. | 28 diapos | 28 diapos |
| P02 — Matières premières, dosages, compatibilité, choix, applications | 1,375 h | 29 p. | 9 714 mots (27 sections + 11 annexes) | 12 423 mots / 72 680 car. (28 sections + 26 annexes) | 28,4 p. | 28,4 p. | 26 diapos | 26 diapos |
| P03 — Charge, compatibilité tensioactifs et électrolytes, protocoles | 1,375 h | 29 p. | 9 754 mots (26 sections + 20 annexes) | 13 600 mots / 79 997 car. (26 sections + 20 annexes) | 28,5 p. | 30,8 p. (DÉPASSEMENT : cible 29 ±0,5, à corriger) | 28 diapos | 28 diapos |
| P04 — Stabilité : pH, température, lumière, emballage | 1,375 h | 29 p. | 9 824 mots (27 sections + 32 annexes) | 13 523 mots / 79 652 car. (27 sections + 40 annexes) | 28,7 p. | 30,6 p. (DÉPASSEMENT : à corriger) | 28 diapos | 28 diapos |
| P05 — Deux sérums peptidiques : calculs et procédés | 1,375 h | 29 p. | 9 766 mots (27 sections + 30 annexes A→AD) | 14 097 mots / 81 078 car. (27 بخش + ۶۵ پیوست) | 28,6 p. | 31,2 p. (DÉPASSEMENT : à corriger) | 30 diapos | 30 diapos |
| P06 — Masque capillaire protéiné : tests et mèches | 1,375 h | 29 p. | 9 860 mots (27 sections + 8 annexes A→H) | 48 000+ car. traduits + annexes complémentaires (27 sections + annexes الف→ذ, تکمیلی ۱→۳۱) ; compteur 28,3 p. | 28,8 p. | 30 diapos | 30 diapos | 30 diapos | 30 diapos |
| P07 — Atelier BPL : fabrication, échantillonnage, données | 1,375 h | 29 p. | 9 797 mots / 28,6 p. (FR complet, 22 sections + exercices, cas, glossaire, sources) | FA : 12 970 mots, 28,5 p. (traduction fidèle + annexes FA-only ۱–۲۵, ajouts signalés, validés par l'utilisateur) | 3 figures f07p7 (PNG+SVG) | 30 diapos | 30 diapos | 2 PPTX, 0 alerte | à faire | à faire | à faire |
| P08 — Évaluation de sécurité, revendications, examen final | 1,375 h | 29 p. | 9 807 mots / 28,7 p. (FR complet : 31 sections, exercices, cas, glossaire, carte, sources) | 12 619 mots / 28,6 p. (traduction fidèle + annexes FA-only signalées « افزوده », validées : « créer du contenu jusqu'à 29 pages ») | photos existantes (f02, f04), pas de nouvelle figure | 30 diapos | 30 diapos | 2 PPTX, 0 alerte | — | — | — |

Notes :
- F07 P01 FR : 22 sections (alphabet des acides aminés, classes de chaînes latérales, charge et point isoélectrique, liaison peptidique, quatre niveaux de structure, dénaturation/hydrolyse/agrégation, hydrolysats commerciaux, moyennes de masse et polydispersité, méthodes analytiques, barrière cutanée, règle des 500 Da, méthodes de preuve, fibre capillaire, adsorption/pénétration/réparation, cas du blé et allergénicité, sécurité et allégations, dix questions au fournisseur, trois cas d'école, atelier de calculs, dix exercices corrigés, quinze questions, dix FAQ, glossaire, synthèse) + 9 annexes (protocole de lecture d'une fiche, tableau des masses, références, grille d'évaluation, dix calculs, plan de séance et questions ouvertes, douze vérifications d'achat, lexique des erreurs, note d'usage).
- Toutes les valeurs numériques sont des ordres de grandeur explicitement signalés ; les références citées sont celles du document source (Bos & Meinardi 2000 ; Burnett et al. ; Laurière et al. 2006 ; Malinauskyte et al. 2021 ; Fernandes et al. 2023 ; SCCS ; règlements 1223/2009 et 655/2013).
- F07 P01 FA : درآمد + ۲۶ بخش (الفبای اسیدهای آمینه، پیوند پپتیدی، چهار سطح ساختار، واسرشتگی/هیدرولیز/تجمع، هیدرولیزات تجاری، میانگین جرم و پلی‌دیسپرسیتی، روش‌های شناسایی، سد پوستی، قاعدهٔ ۵۰۰ دالتون، اثبات نفوذ، تار مو، جذب/نفوذ/ترمیم، پروندهٔ گندم، ایمنی و ادعا، خواندن برگهٔ فنی، سه پروندهٔ آموزنده، کارگاه محاسبات، ده تمرین، پانزده پرسش کنترل، ده پرسش متداول، واژه‌نامه، جمع‌بندی، هفت خوان توسعه، طبقه‌بندی مواد، سناریوهای تولید، چهار جدول تصمیم) + ۱۷ پیوست (پروتکل خواندن برگه، جدول جرم‌ها، منابع، شبکهٔ ارزیابی، پانزده محاسبه، سه پروتکل، عیب‌یابی دوازده حالت، ده برگهٔ تمرین، چهار کاربرد، جدول بیست اسید آمینه، برنامهٔ جلسه، دوازده بررسی خرید، پایداری، ایمنی کار، چک‌لیست، خلاصهٔ یک‌صفحه‌ای، پل به بخش دو).
- F07 P01 : 7 figures créées (`f07-quatre-niveaux`, `f07-masses-peptides`, `f07-mn-mw`, `f07-trois-voies`, `f07-500-da`, `f07-fibre-capillaire`, `f07-trois-mecanismes`), 2 decks JSON (FR + FA, 28 diapos chacun) et 2 PPTX, 0 alerte de débordement.
- F07 P02 FR : 27 sections (fiche technique 18 lignes, nomenclatures, trois procédés d'hydrolyse, huit familles d'hydrolysats, peptides de synthèse, dosage en matière active, fourchettes par application, solutions mères, pH et charge, tensioactifs, conservateurs, électrolytes, oxydation, microbiologie, quatre cas d'application, matrice de décision, coût réel, allégations, dix erreurs d'achat, trois cas d'approvisionnement, atelier de cinq calculs, dix exercices, quinze questions, glossaire, synthèse, passage à l'échelle) + 11 annexes (protocole de solution mère, compatibilité rapide, plan de séance, références, grille d'évaluation, spécification d'achat type, lexique des erreurs, note d'usage, sept vérifications, dix documents à archiver, trois phrases pour l'achat).
- Attention au compteur : le nombre de mots retenu est celui du DOCX (paragraphes + cellules) ; compter sur le markdown surestime d'environ 8 % à cause des barres de tableau.
- F07 P02 FA : ۲۸ بخش + ۲۶ پیوست (الف تا و) — برگهٔ فنی، نام‌ها، روش‌های هیدرولیز، هشت خانواده، پپتیدهای سنتزی، دوز بر مبنای مادهٔ مؤثر، بازه‌های مصرف، محلول مادر، pH و بار، سورفکتانت‌ها، نگه‌دارنده‌ها، الکترولیت‌ها، اکسیداسیون، میکروبیولوژی، چهار کاربرد، ماتریس تصمیم، هزینهٔ واقعی، مقررات و ادعا، ده خطای خرید، سه پروندهٔ تأمین، کارگاه پنج محاسبه، ده تمرین، پانزده پرسش کنترل، واژه‌نامه، جمع‌بندی، سه پروتکل، انتقال به مقیاس؛ پیوست‌ها شامل ۱۵ محاسبه، عیب‌یابی ۱۲ حالت، مشخصهٔ خرید، آزمون پایان، ۲۰ سند، سه تأمین‌کننده و راهنمای یک‌صفحه‌ای.
- F07 P02 : 7 figures (`f07p2-fiche-18-lignes`, `f07p2-trois-procedes`, `f07p2-trois-niveaux`, `f07p2-deux-lots`, `f07p2-cout-matiere-active`, `f07p2-compatibilite`, `f07p2-trois-protocoles`), 2 decks JSON (26 diapos) et 2 PPTX, 0 alerte.
- F07 P03 FR : 26 sections (origine de la charge, pH/charge/solubilité, quatre méthodes de mesure, point isoélectrique pratique, fibre chargée, quatre mécanismes d'adsorption, compétition, quatre familles de tensioactifs, rapport molaire calculé, électrolytes et seuil de trouble, polymères, conservateurs cationiques, chélatants, cinq protocoles, plan d'essai à douze expériences, quatre cas de formule, douze symptômes, atelier de charge, exercices, quinze questions, glossaire, synthèse) + 20 annexes (fiche de test, décision rapide, plan de séance, références, grille, plan d'essai rempli, lexique, dix règles, trois erreurs de diagnostic, sept vérifications, note d'usage, protocoles de terrain, vingt essais, exercices supplémentaires, trois systèmes tensioactifs, glossaire des interactions, dix FAQ, trois phrases, une page, clôture).
- F07 P03 FA : ۲۶ بخش + ۲۰ پیوست (الف تا غ) — خاستگاه بار، pH و انحلال‌پذیری، چهار روش اندازه‌گیری، نقطهٔ ایزوالکتریک، تار مو، چهار سازوکار جذب، رقابت، چهار خانوادهٔ سورفکتانت، نسبت مولی، الکترولیت و آستانهٔ کدری، پلیمرها، نگه‌دارنده‌های کاتیونی، کلات‌کننده‌ها، پنج پروتکل، برنامهٔ دوازده آزمایش، چهار پروندهٔ فرمول، دوازده نشانه، کارگاه پنج محاسبه، ده تمرین، پانزده پرسش، واژه‌نامه، جمع‌بندی؛ پیوست‌ها: برگهٔ آزمون، درخت تصمیم، طرح جلسه، منابع، شبکهٔ ارزیابی، جدول عیب‌یابی تفصیلی، چهار مطالعهٔ موردی، ده قاعده، آزمون بیست‌گانه، واژه‌نامهٔ دوزبانه، ده پرسش متداول، سه پروتکل، مقایسهٔ سامانه‌ها، سه خطای تشخیص، هفت بررسی، سند تصمیم نمونه، یک صفحه، شش محاسبه، پرسش‌های کار گروهی، سه سناریوی کارگاهی و چهار تمرین ترکیبی. Latin contrôle : 0 (`pKa` → « پی‌کا ») ; seuls le glossaire bilingue et les sigles (CMC, FDS) restent en latin.
- F07 P03 : 7 figures (`f07p3-charge-ph`, `f07p3-quatre-mecanismes`, `f07p3-ratio-molaire`, `f07p3-seuil-trouble`, `f07p3-competition`, `f07p3-douze-symptomes`, `f07p3-programme-essais`) en PNG + SVG, 2 decks JSON (28 diapos) et 2 PPTX, 0 alerte de débordement.
- F07 P04 FR : 27 sections (trois stabilités, six mécanismes, pH et profils de vitesse, Arrhenius et Q10, lumière, oxygène et métaux, eau et migration, emballage, vieillissement des interactions, challenge ISO 11930, plan de stabilité, zones climatiques et PAO, six méthodes de mesure, critères d'acceptation, extrapolation honnête, onze échecs typiques, trois cas — sérum, masque, shampooing, atelier de cinq calculs, dix exercices, quinze questions, glossaire, synthèse, coût d'une instabilité, atelier de trois situations) + 32 annexes (fiche de stabilité, plan type, dix calculs, références, grille, tableau des emballages, lexique, dix règles, trois erreurs, sept vérifications, protocole couleur, résumé du challenge, trois protocoles de terrain, vingt essais, cinq exercices, glossaire des interactions, dix FAQ, trois phrases, une page, clôture, plan rempli, six mécanismes, produit anhydre, gel douche, vingt valeurs, deux stress, dix documents, note d'usage, trois phrases, douze points d'usine, cinq questions d'emballage, dernière vérification).
- F07 P04 FA : ۲۷ بخش + ۴۰ پیوست (الف تا م و پیوست‌های تکمیلی ۱ تا ۱۸) — سه پایداری، شش سازوکار، آرنیوس، نور، اکسیژن، آب، بسته‌بندی، آزمون چالش، برنامه، مناطق اقلیمی، شش روش، معیارها، برون‌یابی، یازده شکست، سه پرونده، کارگاه پنج محاسبه، ده تمرین، پانزده پرسش، واژه‌نامه، جمع‌بندی، هزینه، سه وضعیت؛ پیوست‌ها: برگه، برنامهٔ نمونه، ده محاسبه، منابع، شبکهٔ ارزیابی، جدول بسته‌بندی، واژه‌نامهٔ خطاها، ده قاعده، سه خطا، هفت بررسی، واژه‌نامهٔ برهم‌کنش، سه پروتکل، رنگ، چالش، بیست آزمون، پنج تمرین، ده پرسش، یک صفحه، نمونهٔ پرشده، شش سازوکار، بیست مقدار، محصول بی‌آب، ژل دوش، دو تنش، دوازده نقطهٔ کارخانه، ده سند، پنج پرسش بسته‌بندی، آخرین بررسی، طرح جلسه، ۲۴ آزمون بسته‌بندی، ۱۴ خانوادهٔ محصول، سه سناریو، هشت خطای محاسبه، مقایسهٔ روش‌ها، پانزده اصطلاح دوزبانه، بیست پرسش پایانی، پرسش‌های گروهی، خلاصهٔ اجرایی، برنامهٔ چهار هفته‌ای، جدول تصمیم، ده پرسش از تأمین‌کننده، هشت درس، ۲۴ معیار، پرسش و پاسخ مدیریت، پانزده جمله و سه جدول پرونده.
- F07 P04 : 7 figures (`f07p4-trois-stabilites`, `f07p4-facteurs-vitesse`, `f07p4-projection`, `f07p4-fenetre-ph`, `f07p4-plan-stabilite`, `f07p4-emballages`, `f07p4-cout`) en PNG + SVG, 2 decks JSON (28 diapos) et 2 PPTX, 0 alerte. Facteurs de vitesse vérifiés par le calcul (Ea 50/80/100 kJ/mol : 2,6/4,7/6,9 à 25 → 40 °C ; 4,8/12,1/22,6 à 25 → 50 °C ; 4,3/10,2/18,2 à 5 → 25 °C).
- F07 P05 FR : 27 sections (deux briefs, cahier des charges, choix des peptides, dosage en matière active, formule A ligne par ligne, formule B ligne par ligne, tampon citrate calculé et mesuré, conservateurs, chélatant, gélifiants, solubilisation, coût matière, procédé A, procédé B, points critiques, contrôles en cours, rendement et flacons, passage de 5 à 50 kg, spécifications, plan de stabilité, deux erreurs classiques, atelier de cinq calculs, dix exercices corrigés, quinze questions, glossaire, synthèse, passage à la partie 06) + 30 annexes A→AD (fiche de calcul, tableau des pesées, plan de séance, références, grille d'évaluation, spécification d'achat, lexique des erreurs, note d'usage, sept vérifications, dix documents, trois phrases, une page pour le poste, note de clôture, puis variantes de formule, Q/R courtes, vérifications de lancement, calculs détaillés, guides de dépannage et tableaux de conversion).
- F07 P05 FA : ۲۷ بخش + ۶۵ پیوست (الف تا ژ و « تکمیلی ۱ تا ۳۸ » : برگهٔ محاسبه، جدول توزین، طرح جلسه، منابع، شبکهٔ ارزیابی، مشخصهٔ خرید پپتید، واژه‌نامهٔ خطاها، یادداشت کاربری، هفت بررسی، ده سند، سه جمله، یک صفحه برای خط تولید، سه درس، سه پرسش، صفحهٔ مرجع محاسبات، عیب‌یابی، ۸ جدول توزین ۵ و ۲۰ کیلوگرمی، ۱۶ جدول مقایسه‌ای، ۲۴ بررسی پیش از ساخت، ۲۰ پرسش و پاسخ، ۱۵ پرسش پایانی). Contrôles : 0 résidu `**`/`## `/`|---`, 0 CJK, latin limité aux sigles (HEC, EDTA, ISO, pH) ; « pKa » → « پی‌کا ».
- F07 P05 : 7 figures (`f07p5-deux-briefs`, `f07p5-matiere-active`, `f07p5-composition`, `f07p5-procede`, `f07p5-tampon`, `f07p5-cout`, `f07p5-bilan-matiere`) en PNG + SVG, 2 decks JSON (30 diapos chacun) et 2 PPTX, 0 alerte de débordement. Chiffres pivots : dosage 0,556 % (28 g) et 0,421 % (21 g) ; citrate rapport 2,5 à pH 5,2 et 6,3 à 5,6 ; coût 8,86 €/5 kg (A) et 7,44 €/5 kg (B) ; rendement 4 885 g → 159 flacons → 147.
- F07 P06 : 7 figures `f07p6-*` (PNG + SVG) générées par `outils/figures_f07_p06.py` et relues (légende et annotation corrigées). Valeurs de tenue, de peignage et de résultats = données pédagogiques. Corrections scientifiques appliquées (aucune méthode au biuret sur acides aminés libres ; réduction de force de peigne citée avec sa source). P06 : decks FR/FA (30 diapos) générés par `outils/decks_f07_p06.py`, 2 PPTX, `check_pptx.py` 0 alerte. **P06 terminée.**
- Prochaines étapes F07 : P06 decks/PPTX, P07 (atelier BPL), P08 (sécurité et allégations), puis les 2 PPTX agrégés de la formation.



**Décisions et suivi (session P06–P07)**
- P06 : annexes FA-only (exercices, cas 4–6, glossaire, examen, annexes complémentaires 1–31) **validées par l'utilisateur** ; elles restent dans le FA.
- P06 : attribution corrigée dans les decks (Tham et al. 2026 : rang de réduction de force de peigne, non dépôt).
- P06 à vérifier avant diffusion : point isoélectrique de la kératine « voisin de 3,7 » (deck, non sourcé) ; « huit mèches par formule » et seuils de détection (deck, non sourcés) ; cas d'école chiffrés (valeurs pédagogiques, à signaler comme telles).
- P07 FR : complet (`F07-Partie-07-FR.md`, DOCX `enrichi-21p/Formation-07/FR/F07-Partie-07-Atelier-BPL-FR.docx`, 28,6 p.). FA, DOCX FA, figures et decks non commencés.

- P07 FA : traduction fidèle complète (`sources/Formation-07/F07-Partie-07-FA.md`, DOCX `enrichi-21p/Formation-07/FA/F07-Partie-07-Atelier-BPL-FA.docx`) : 18,8 p. au compteur FA, soit 10 p. sous la cible. Le FA P06 avait été complété par des annexes FA-only validées ; pour P07, la décision reste à prendre (annexes complémentaires ou acceptation de l'écart). Figures, decks FR/FA et PPTX non commencés.

- P07 FA : décision utilisateur « annexes » retenue. Annexes complémentaires ۱–۲۵ ajoutées (non des traductions : séries de fiches, mise à l'échelle 5 kg, pH, pesée à rétention, cas, questions). Source : `F07-Partie-07-FA.md`, DOCX 28,5 p. Les nombres des annexes ont été recalculés (P0/P1 à 1 000 g, moyenne P1 59,2 %, écart type 0,36, IC 95 % sur n = 3 : 58,3–60,1).

- P07 : figures `f07p7-flux-lot`, `f07p7-derive-ph`, `f07p7-tolerance-pesee` (`outils/figures_f07_p07.py`), relues ; cas pH corrigé (4,03 et 4,05 à la place de 4,04 et 4,06, pour rester dans la tolérance ±0,05, bornes incluses) dans FR et FA. Decks FR/FA 30 diapos (`outils/decks_f07_p07.py`), PPTX 0 alerte. **P07 terminée sauf validation.** Reste F08 et P08 de la Formation 07 (P08 : sécurité et allégations).

- P08 FR : complet (`sources/Formation-07/F07-Partie-08-FR.md`, DOCX `enrichi-21p/Formation-07/FR/F07-Partie-08-Securite-Allegations-FR.docx`, 28,7 p.). À vérifier avant publication : article 23 (cosmétovigilance) et annexe III (seuils des allergènes), non confirmés dans la version consolidée. FA, DOCX FA, figures, decks et PPTX non commencés.
- P08 FA : traduction fidèle complète + annexes FA-only (pièces signalées « افزوده ») (`sources/Formation-07/F07-Partie-08-FA.md`, DOCX `enrichi-21p/Formation-07/FA/F07-Partie-08-Securite-Allegations-FA.docx`, 19,1 p.). Écart de 10 p. avec la cible : décision utilisateur requise (annexes FA-only signalées, comme P07, ou acceptation de l'écart). Figures, decks et PPTX non commencés.
- P08 : decks FR/FA (`outils/decks_f07_p08.py`, 30 diapos chacun) et PPTX (`presentations/F07-Partie-08-Dire-Vrai-Prouver-Proteger-{FR,FA}.pptx`, 0 alerte). **P08 terminée sauf validation.** Reste à faire pour F07 : parties 02 à 08 (vérification du niveau de densité et de sources), puis présentations agrégées.

- **Contrôle du 2026-10-26** : décomptes FA recalculés à partir des sources (caractères / 2 600) et des DOCX reconstruits. P01 28,9 ; P02 28,4 ; P03 30,8 ; P04 30,6 ; P05 31,2 ; P06 28,3 ; P07 28,6 ; P08 28,6. P03, P04 et P05 FA dépassent la tolérance de ±0,5 p. et demandent une décision (réduction des annexes FA-only ou validation de l'écart).
- **Décision utilisateur (2026-10-26)** : écart FA accepté pour P03 (30,8 p.), P04 (30,6 p.) et P05 (31,2 p.). Aucune coupe.
- **F07 — PPTX agrégés « Parcours complet »** : `presentations/Formation-07-Parcours-Complet-{FR,FA}.pptx`, 215 diapos chacun (8 decks de partie, couvertures et fins intermédiaires retirées), 0 alerte. Decks : `sources/Formation-07/F07-Parcours-complet-deck{,-FA}.json`. **Lot F07 terminé** (textes FR et FA, DOCX, decks et PPTX des parties 01 à 08, et agrégés). En attente de validation du ton et de la densité avant F08.

## Formation 08 — Émulsions complètes (16 h, 8 parties de 2 h, cible 42 p. par partie)

- **F08 P01 FR : complet** (`sources/Formation-08/F08-Partie-01-FR.md`, DOCX `enrichi-21p/Formation-08/FR/F08-Partie-01-Fondements-Interface-Phases-HLB-HIPE-FR.docx`, 14 386 mots, **42,1 p.**). Sections 1 à 45 : tension interfaciale, tensioactifs, HLB, HIPE, procédé, contrôle, matières du catalogue, atelier HLB, exercices (26), cas (9), glossaire, carte, sources.
- À vérifier avant publication : Bancroft 1913, Griffin 1954 (pagination), Davies 1957 (pagination) signalés « non vérifiés » dans les sources ; toutes les valeurs de HLB, rHLB, dosages et exemples statistiques sont marquées pédagogiques ou à confirmer sur fiche.
- **F08 P01 FA : complet** (`sources/Formation-08/F08-Partie-01-FA.md`, DOCX `enrichi-21p/Formation-08/FA/F08-Partie-01-Fondations-Interface-Phases-HLB-HIPE-FA.docx`, 20 653 mots, **41,7 p.**). Traduction fidèle (28,5 p.) + annexes FA-only signalées « افزوده » : الف à ه (unités, fiche HLB, exemples résolus, révision, glossaire, rapport, contrôle, calendrier, liens, statistiques, exercices, équipements, arbre de décision, guide HLB, lexique, transfert, programme, QCM, fiche gouttes, sécurité, calculs rapides, واژگان حسی, fiche de suivi, questions d'animation, synthèse, راهنمای جاروب HLB, نمادها). Décision utilisateur `f08p01_fa_gap` (annexes FA-only).
- **F08 P02 FR : complet** (`sources/Formation-08/F08-Partie-02-FR.md`, DOCX `enrichi-21p/Formation-08/FR/F08-Partie-02-Matieres-Premieres-Emulsifiants-PGPR-Magnesium-FR.docx`, 14 207 mots, **41,5 p.**). Sections 1 à 61 : matières et documents, INCI/CAS, émulsifiants, Cetearyl Glucoside + Cetearyl Alcohol, PGPR, Magnesium Sulfate, compatibilités, eau et pH, conservation, sécurité, stockage, fiche de matière, ateliers 1 à 6, exercices (18), cas (4), réglementation, procédé APG, qualités PGPR, forme hydratée, démarche en quatre étapes, documentation, recette 500 g, stock, réception, CoA fictif, erreurs de pesée, habilitation, test de compatibilité, impuretés, SDS, glossaire, carte, sources. **Traduction FA complète (traduction fidèle, 26,7 p.), en attente de décision sur l'écart (≈ 15 p.) ; decks et PPTX non commencés.**
- **F08 P02 FA : complet** (`sources/Formation-08/F08-Partie-02-FA.md`, DOCX `enrichi-21p/Formation-08/FA/F08-Partie-02-Matieres-Premieres-Emulsifiants-PGPR-Magnesium-FA.docx`, 19 171 mots, **41,6 p.**). Traduction fidèle (26,7 p.) + annexes FA-only signalées « افزوده » (décision `f08p02_fa_gap` = annexes) : الف à ی (unités, formules de dose, noms et numéros, 30 questions, lexique FR/FA, rapport de test, checklist de stockage, calendrier de 30 jours, statistiques sur trois répliques, 10 exercices calculés, équipements, arbre de décision, pesée par différence, analyse d'un échec, 20 QCM, fiches matière complètes, 10 exercices complémentaires, modèle d'écart, procédures opératoires pour réception, pesée, pH, viscosité et échantillon de référence, 10 QCM 21–30, matrice de risques, guide de l'animateur, examen de fin de partie, grille d'évaluation pratique, table de conversions, chronologie de réception, auto-évaluation, check-list pré-fabrication, grille pratique, tableau des erreurs). Les exemples chiffrés sont marqués « نمونه » ou « فرضی ». Validé par l'utilisateur (`f08p02_validation`). Decks `outils/decks_f08_p02.py` → `sources/Formation-08/F08-Partie-02-deck{,-FA}.json` (27 diapos chacun) ; PPTX `presentations/F08-Partie-02-Matieres-Premieres-PGPR-Magnesium-{FR,FA}.pptx` (27 diapos, 0 alerte).
- **F08 P03 FR : complet** (`sources/Formation-08/F08-Partie-03-FR.md`, DOCX `enrichi-21p/Formation-08/FR/F08-Partie-03-Trois-Rapports-Phase-Formules-O-W-W-O-HIPE-FR.docx`, 14 239 mots, **41,6 p.**). 77 sections : fraction volumique φ et densités, régimes O/W, W/O et HIPE (seuil 0,74), formules de référence 100 g et 500 g, surface S_V = 6φ/d, quantité minimale de tensioactif (Γ d'exemple 3 mg/m²), viscosité et modèle de sphères rigides, inversion de phase, tests de régime, stabilité (crémage, coalescence, mûrissement), ateliers 1 à 5, exercices 1 à 27 (corrigés), cas 1 à 8, crémage par la loi de Stokes (ordre de grandeur), rhéologie, dossier de formule, glossaire, carte, sources. Valeurs marquées pédagogiques ou exemples de calcul ; références : Griffin 1949, Princen & Kiss 1986 (confirmées) ; Krieger-Dougherty à vérifier. Restent à faire : FA traduction fidèle, annexes FA-only (افزوده) si l'écart dépasse ±0,5 p., decks et PPTX.
- **F08 P03 FA : complet** (`sources/Formation-08/F08-Partie-03-FA.md`, DOCX `enrichi-21p/Formation-08/FA/F08-Partie-03-Trois-Rapports-Phase-Formules-O-W-W-O-HIPE-FA.docx`, **41,7 p.** mesurés à 2 600 caractères/page, soit dans ±0,5 p. de 42). Traduction fidèle des 77 sections (≈ 26 p.) + annexes FA-only signalées « افزوده » (≈ 15,6 p.) : conversions, grille de calcul φ, tableaux de volumes, surfaces et Stokes, protocole de dilution, exercices supplémentaires résolus, modèle de rapport de régime, plan de stabilité, quiz, fiche HIPE pédagogique, glossaire, lexique trilingue, sources.
- **F08 P03 — révision de densité (demande utilisateur : « pas assez dense »)** : sections 1, 2, 3, 9, 12 et 16 réécrites en FR et FA à volume constant (étapes de calcul explicites, deux cas opposés, repères de travail). FR 14 223 mots, 41,6 p. ; FA 41,7 p. Les autres sections ne sont pas encore révisées : extension à décider après validation.
- **F08 P03 — décision utilisateur** : validation en l'état (six sections révisées, reste de la partie inchangé). Passage à P04 autorisé. Pas de révision de densité supplémentaire sur P03.
- **F08 P03 decks** : `outils/decks_f08_p03.py` → `sources/Formation-08/F08-Partie-03-deck{,-FA}.json` (29 diapos chacun). PPTX `presentations/F08-Partie-03-Trois-Rapports-Phase-Formules-O-W-W-O-HIPE-{FR,FA}.pptx` (29 diapos, 0 alerte). Aucun visuel (pas de figure dédiée à ce stade).
- **F08 P03 — point de vigilance** : le FR corrige la phase externe de la section 8 (18,3 + 2,1 = 20,4 mL, φ = 80 ÷ 100,4 = 0,80). Exemples (Γ = 3 mg/m², densités, recettes) marqués pédagogiques.
- Vérifications à faire avant publication P02 : numéros CAS (Cetearyl Glucoside, PGPR, sulfate de magnésium) et HLB du PGPR, sur CoA et fiches fournisseurs ; doses et températures marquées d'exemple.
- F08 P01 decks : `outils/decks_f08_p01.py` → `sources/Formation-08/F08-Partie-01-deck{,-FA}.json` (27 diapos chacun). PPTX `presentations/F08-Partie-01-Fondations-HLB-HIPE-{FR,FA}.pptx` (27 diapos, 0 alerte). Decks sans figures ni photos (aucun visuel F08 préparé). **F08 P01 terminée sauf validation.** Reste P02 à P08, cours par cours.
- **F08 P04 — FR rédigée** : `_pilotage/sources/Formation-08/F08-Partie-04-FR.md` (79 sections, environ 14 270 mots, cible 14 400, écart ≈ −0,4 p. dans la tolérance). Relecture de la partie 14 à 25 faite ; corrections : renvois de la section 21 (parties 02 et 05), maximum/plateau de la section 25, seuil arbitraire retiré de la section 22. Exemples pédagogiques ; références Davies 1957 et Bancroft 1913 à vérifier. **En attente** : validation de ton et densité FR, puis traduction FA (même volume), decks et PPTX FR/FA. DOCX non encore construits.
- **F08 P04 — validation utilisateur (FR)** : ton et densité du texte FR confirmés (« Je confirm tous »). Correction ajoutée à la section 43 : HLB 10,8 signifie une formule plus hydrophile, et non plus lipophile.
- **F08 P04 — FA (brouillon complet, à compléter)** : `sources/Formation-08/F08-Partie-04-FA.md`, 79 sections, traduction intégrale. Constat de mesure : le texte FA fait environ 0,83 fois la longueur du FR en caractères (68 900 contre 82 900), soit un écart d'environ 17 %, réparti uniformément. Il faut le combler par une traduction plus complète (sans remplissage) ou par annexes FA-only signalées « افزوده » si la règle de P02 s'applique. Sections 63 à 79 : à élargir en priorité. Pages non mesurables ici (pas de LibreOffice) ; mesure à faire après génération du DOCX.
- **F08 P04 — reste** : FA à compléter, decks JSON FR/FA, PPTX FR/FA, DOCX FR/FA.
- **F08 P04 — FA révisé (mesure)** : 79 sections et 1 020 phrases contre 1 009 en FR (écart de phrases négligeable). Le texte FA fait 69 200 caractères contre 83 000 en FR (ratio 0,83). Ce ratio est dû à la compacité du persan par rapport au français, pas à une omission : la restauration des clauses n'a pas modifié ce ratio. Aucun rallongement artificiel n'a été ajouté. Décision à prendre : accepter le FA comme complet, puis mesurer les pages sur DOCX réel (LibreOffice non disponible dans l'environnement actuel).

- **F08 P04 FA : complet** (`sources/Formation-08/F08-Partie-04-FA.md`, DOCX `enrichi-21p/Formation-08/FA/F08-Partie-04-HLB-rHLB-Calculs-Validation-FA.docx`, 20 374 mots, **41,8 p.** mesurés à 2 600 caractères/page, 108 797 caractères). Traduction fidèle (79 sections, ≈ 26,6 p.) + annexes FA-only signalées « افزوده » (décision `f08p04_fa_pages` = annexes) : pièces ۱ à ۱۶ (glossaire et calculs, modèle de feuille, questions, scale-up, QCM, exercices, guide et dépannage, ateliers, exemple à quatre composants, notation, exercices combinés, chèques-listes, modèle de demande au fournisseur). Exemples chiffrés marqués « نمونه » ou « آموزشی ».
- **F08 P04 FR : DOCX** `enrichi-21p/Formation-08/FR/F08-Partie-04-HLB-rHLB-Calculs-Validation-FR.docx` (14 342 mots, 41,9 p.).
- **F08 P04 decks** : `outils/decks_f08_p04.py` → `sources/Formation-08/F08-Partie-04-deck{,-FA}.json` (29 diapos chacun). PPTX `presentations/F08-Partie-04-HLB-rHLB-Calculs-Validation-{FR,FA}.pptx` (29 diapos, `check_pptx.py` 0 alerte). Aucun visuel.
- **F08 P04 — reste** : relecture complète du FA (section par section) et validation du ton et de la densité FA par l'utilisateur ; puis passage à P05.
- **F08 P04 — validation utilisateur (FA)** : ton et densité du FA confirmés (« oui je valide, passe au cinquième »). **F08 P04 terminée.** Passage à P05.
- **F08 P05 FR — en cours** : plan dans `/home/user/work/f08p05/PLAN.md`. Lots A (sections 1 à 8 : énergie, cisaillement, moyens, durée, température, ordre d'addition, à chaud/à froid) et B (sections 9 à 18 : PIT, montée en température, rupture, refroidissement, pH et électrolytes, air, contrôle, paramètres, tableau de réglage, chaîne de décision) rédigés. **Reste** : lot C (19 à 30 : ateliers, exemples, erreurs, sécurité procédé) et lot D (31 à 40 : exercices, cas, glossaire, carte, sources) ; assemblage ; relecture ; validation FR ; puis FA, DOCX, decks et PPTX.
- **F08 P05 FR : complet, en attente de validation** (`sources/Formation-08/F08-Partie-05-FR.md`, DOCX `enrichi-21p/Formation-08/FR/F08-Partie-05-Procede-Emulsification-Cisaillement-Temperature-FR.docx`, 14 285 mots, **41,8 p.**). 69 sections : énergie et cisaillement, moyens (rotor-stator, HPH, ultrasons, poudres), température et PIT, montée en température, rupture, refroidissement, pH, air, contrôle, paramètres, transfert d'échelle en trois lots, fenêtre de travail, contrôle statistique, inversion de phase en pratique, dépannage, coûts, bilan de matière, cas de réflexion 16 à 20, exercices 1 à 8, glossaire, sources, fiche de procédé, synthèse. Exemples chiffrés marqués pédagogiques ; références Walstra 1993 et Shinoda & Saito 1969 marquées « à vérifier ». Restent : validation FR, puis FA, decks et PPTX.
- **F08 P05 — validation utilisateur (FR)** : ton et densité FR confirmés. Passage à la traduction FA, puis DOCX FA, decks et PPTX FR/FA.
- **F08 P05 FA — complet, en attente de validation** : 69 sections traduites (`sources/Formation-08/F08-Partie-05-FA.md`) + annexes FA-only « افزوده » 1 à 10 (پیوست ۱ à ۲۸ : calculs, fiche, glossaire, Q/R, atelier, exemple, QCM, modèle de rapport, checklists, dépannage, matrice de décision, maintenance, scénario, exercices de transfert, cartes de contrôle, demande de changement, programme pédagogique, intégrité des données, RACI, échantillonnage, indicateurs). DOCX `enrichi-21p/Formation-08/FA/F08-Partie-05-Procede-Emulsification-Cisaillement-Temperature-FA.docx` : **41,7 p.** (108 463 caractères, base 2 600). Decks `sources/Formation-08/F08-Partie-05-deck.json` et `...-deck-FA.json` (28 diapositives chacun, générés par `outils/decks_f08_p05.py`). PPTX FR et FA dans `presentations/`, `check_pptx.py` : 0 alerte sur les deux. Restent : validation FA par l'utilisateur.
- **F08 P05 — validation utilisateur (FA)** : « Je valide, continue ». **F08 P05 terminée.** Passage à F08 P06 (P06 à P08 restent à faire avant F09).
- **F08 P06 — en cours** : plan dans `/home/user/work/f08p06/PLAN.md`; lot FR A (sections 1 à 8) rédigé dans `fr_a.md` (1 043 mots, à densifier avant validation). Lots B à F, FA, DOCX, decks et PPTX à faire.
- **F08 P06 — lot FR A densifié (1 346 mots) et lot FR B (sections 9 à 18, 1 452 mots) rédigés** dans `/home/user/work/f08p06/`. Reste : lots C à F, FR complet, validation FR, FA, DOCX, decks, PPTX.
- **F08 P06 — lot FR C (sections 19 à 30, 1 605 mots) rédigé** dans `/home/user/work/f08p06/fr_c.md`. Reste : lots D (31–42), E (43–55), F (56–69), FR complet, validation FR, FA, DOCX, decks, PPTX.
- **F08 P06 — FR complet en brouillon** : lots A à F rédigés, assemblage `/home/user/work/f08p06/P06_FR_complet.md` (69 sections, 9 057 mots, soit environ 26 p. contre la cible 42 p. ; P05 FR faisait 14 285 mots). Relecture de densité en attente de décision utilisateur. FA, DOCX, decks et PPTX non commencés.
- **F08 P06 FR : complet, en attente de validation** (`sources/Formation-08/F08-Partie-06-FR.md`, DOCX `enrichi-21p/Formation-08/FR/F08-Partie-06-Cisaillement-Taille-Gouttes-Viscosite-Texture-FR.docx`, 14 215 mots, **41,6 p.**). 69 sections (taille de goutte, cisaillement, viscosité, stabilité, distribution D10/D50/D90 et span, rhéologie et modèles, ateliers, erreurs, sécurité, exemple complet, mesures, fenêtre de texture, transfert, tolérances, exercices 1 à 8, cas 16 à 19, glossaire, sources, fiches, synthèse) plus annexes FR A à I (formules, ateliers corrigés, exercices 9 à 12, étude de cas complète, questions d'examen, documents, lecture des résultats). Valeurs chiffrées = exemples pédagogiques. **Références à vérifier avant diffusion** : tout sauf Princen & Kiss 1986 et 1989 (Herschel-Bulkley 1926, Casson 1959, Walstra 1993, Taylor, Lifshitz-Slyozov-Wagner, normes TPA et granulométrie). Restent : validation FR, puis FA, decks et PPTX.
- **F08 P06 — validation utilisateur (FR)** : « Oui et continue ». Passage à la traduction FA (sections 1 à 69, annexes FA-only si nécessaire).
- **F08 P06 FA lot A (sections 1 à 8)** rédigé dans `/home/user/work/f08p06/fa_a.md` (16 427 caractères). Reste : lots FA B (9–18), C (19–30), D (31–42), E (43–55), F (56–69), annexes FR A–I à traduire, puis assemblage, DOCX, decks, PPTX.
- **F08 P06 FA lot B (sections 9 à 18)** rédigé dans `/home/user/work/f08p06/fa_b.md` (18 357 caractères). Reste : lots FA C (19–30), D (31–42), E (43–55), F (56–69), annexes FR A–I à traduire, assemblage, DOCX, decks, PPTX.
- **F08 P06 FA lot C (sections 19 à 30)** rédigé dans `/home/user/work/f08p06/fa_c.md`. Reste : lots FA D (31–42), E (43–55), F (56–69), annexes FR A–I, assemblage, DOCX, decks, PPTX.
- **F08 P06 FA complet, en attente de validation** : `sources/Formation-08/F08-Partie-06-FA.md`, 69 sections FA + annexes FA A à I + annexes FA-only J à Z (protocole rhéométrique, étude de cas 2 à 4, plan 2³ commenté, vocabulaire EN–FA, critique de rapport, plan de validation, arbre de décision, sigles). 108 457 caractères, **41,7 p.** (DOCX `enrichi-21p/Formation-08/FA/F08-Partie-06-Cisaillement-Taille-Gouttes-Viscosite-Texture-FA.docx`). Les annexes FA-only sont des développements sourcés ou pédagogiques, non du remplissage ; les valeurs restent des exemples. Références à vérifier : ISO 13320, Stokes (référence exacte), normes TPA. Decks `outils/decks_f08_p06.py` → `sources/Formation-08/F08-Partie-06-deck.json` et `-deck-FA.json` (29 diapositives chacun) ; PPTX FR et FA dans `presentations/`, `check_pptx.py` : 0 alerte. DOCX FR à jour (41,6 p.). En attente de validation FA.
- **F08 P06 FA : validation utilisateur** (« je valide et termine »). P06 terminée (FR et FA validés, DOCX, decks et PPTX faits). Passage à F08 P07.
- **F08 P07 démarrée** : plan `/home/user/work/f08p07/PLAN.md` (69 sections, lots A à F, annexes A à I) ; lot FR A (sections 1 à 8) rédigé dans `/home/user/work/f08p07/fr_a.md`. Reste : lots FR B à F, annexes, FR complet, validation FR, puis FA, DOCX, decks et PPTX. P08 à faire ensuite.
- **F08 P07 FR complet, en attente de validation FR** : `sources/Formation-08/F08-Partie-07-FR.md` (69 sections, annexes A à I, annexes FR-only J à Z), DOCX `enrichi-21p/Formation-08/FR/F08-Partie-07-Travaux-Pratiques-Microscopie-Centrifugation-FR.docx` 14 308 mots, **41,8 p.**. Valeurs = exemples pédagogiques ; références à vérifier : Stokes, ISO 13320, normes de granulométrie. Reste : validation FR, puis FA, decks, PPTX ; P08 ensuite.
- **F08 P07 FR : validation utilisateur** (« je valide »). Passage aux decks et PPTX FR de P07, puis FA de P07 et P08 (FR et FA).
- **F08 P07 decks et PPTX FR** : `outils/decks_f08_p07.py`, deck JSON 26 diapositives, PPTX `presentations/F08-Partie-07-Travaux-Pratiques-Microscopie-Centrifugation-FR.pptx`, 0 alerte. Reste : FA de P07 (texte, DOCX, deck, PPTX), puis P08 FR et FA.
- **F08 P07 FA en cours** : lots FA A (1–8), B (9–18), C (19–30), D (31–42) rédigés dans `/home/user/work/f08p07/fa_*.md`. Reste : lots FA E (43–55), F (56–69), annexes FA A–Z, assemblage, DOCX FA, deck FA, PPTX FA. Puis P08 FR et FA.
- **F08 P07 FA : 69 sections traduites** (`/home/user/work/f08p07/P07_FA_sections.md`, 39 963 caractères, ~15,4 p.). Reste : annexes FA A à Z (traduction des annexes FR et annexes FA-only pour atteindre ~42 p.), assemblage, DOCX FA, deck FA (26 diapositives), PPTX FA. Puis P08 FR (rédaction, DOCX, deck, PPTX) et P08 FA.
- **F08 P07 FA : état** : sections 1–69 et annexes FA A à I rédigées (`/home/user/work/f08p07/P07_FA_complet.md`, 46 186 caractères, ~17,8 p.). Reste pour atteindre ~42 p. : annexes FA J à Z (traduction des annexes FR J à Z puis annexes FA-only), DOCX FA, deck FA, PPTX FA. Puis P08 FR et FA.
- F08 P07 FA : traduction complete des 69 sections et des annexes A a Z (68 762 caracteres, environ 26,4 p.). Reste pour environ 42 p. : environ 40 000 caracteres d annexes FA-only, puis DOCX FA, deck FA (26 diapositives), PPTX FA. Puis P08 FR et FA.
- F08 P07 FA : texte complet (69 sections, annexes A à AW), DOCX FA 41,6 p. (`enrichi-21p/Formation-08/FA/F08-Partie-07-Travaux-Pratiques-Microscopie-Centrifugation-FA.docx`). Restent : relecture des sections 19 à 69 et des annexes J à AW, deck FA, PPTX FA.
- F08 P07 FA : validé par l utilisateur (« je valide »). Deck FA 26 diapositives (`_pilotage/outils/decks_f08_p07_fa.py`, `sources/Formation-08/F08-Partie-07-deck-FA.json`), PPTX FA `presentations/F08-Partie-07-Travaux-Pratiques-Microscopie-Centrifugation-FA.pptx`, 0 alerte. P07 terminée (FR et FA).
- F08 P08 FR, lot A (sections 1 à 8) rédigé : `sources/Formation-08/F08-Partie-08-FR-lot-A-brouillon.md` (plan : `/home/user/work/f08p08/PLAN.md`). En attente de validation de ton et densité avant les lots B à F.
- F08 P08 FR, lot B (sections 9 à 18) rédigé en brouillon : `sources/Formation-08/F08-Partie-08-FR-lot-B-brouillon.md`. Lots A et B en attente de validation de ton et de densité.
- F08 P08 FR : lots A et B validés par l utilisateur (« C est bon continue »). Lot C (sections 19 à 30) rédigé en brouillon : `sources/Formation-08/F08-Partie-08-FR-lot-C-brouillon.md`, en attente de validation.
- F08 P08 FR : lot C validé ( je valide et maintenant continue ). Lot D (sections 31 à 42, dossier de transfert, critères, validation, libération) rédigé en brouillon : `sources/Formation-08/F08-Partie-08-FR-lot-D-brouillon.md`, en attente de validation.
- F08 P08 FR : lot E (sections 43 à 55 : étude de cas complète 20 L vers 200 L, corrigés P1 à P4, QCM 1 à 5, réflexion Q1 à Q3) rédigé en brouillon : `sources/Formation-08/F08-Partie-08-FR-lot-E-brouillon.md`. Lot D en attente de validation.
- F08 P08 FR : lots D, E validés (« Je valide tous »). Lot F (sections 56 à 69) rédigé ; texte FR assemblé `sources/Formation-08/F08-Partie-08-FR.md` (69 sections, 9 788 mots avec annexe A-C, 28,6 p. sur 42). Annexes FR A (formules), B (fiche de transfert), C (tableau d échelle) rédigées. Reste ~13 p. d annexes FR (D à H), puis DOCX FR, deck FR, PPTX FR.
- F08 P08 FR terminée : texte 69 sections + annexes A à P, 14 310 mots, DOCX FR 41,8 p. (`enrichi-21p/Formation-08/FR/F08-Partie-08-Etude-Industrielle-Mise-Echelle-Diagnostic-FR.docx`). Deck FR 25 diapositives (`outils/decks_f08_p08.py`), PPTX FR (`presentations/F08-Partie-08-Etude-Industrielle-Mise-Echelle-Diagnostic-FR.pptx`), 0 alerte.
- F08 P08 FA : traduction de l intégralité FR (69 sections, annexes A à P) en brouillon : `sources/Formation-08/F08-Partie-08-FA-brouillon.md`, 69 194 caractères, environ 26,6 p. sur 42 (écart d environ 40 000 caractères). Non relu ; deck et PPTX FA non faits. Reste : annexes FA-only réelles pour atteindre la cible, relecture, DOCX FA, deck FA, PPTX FA.
- F08 P08 FA (contexte reconstruit) : brouillon mis à jour avec les annexes FA-only Q à V (exercices, études de cas, questions, fiches, gabarit de rapport). Mesure : environ 82 700 caractères, soit environ 31,8 p. sur 42. Reste à écrire environ 26 000 caractères, relire, puis construire DOCX, deck et PPTX FA.
- F08 P08 FA : texte complet 69 sections + annexes A à AD (annexes FA-only Q à AD ajoutées), 106 445 caractères, DOCX FA 40,9 p. (`enrichi-21p/Formation-08/FA/F08-Partie-08-Etude-Industrielle-Mise-Echelle-Diagnostic-FA.docx`). Non encore relu intégralement. Deck FA et PPTX FA non faits (decks_f08_p08_fa.py à écrire).
- F08 P08 FA terminée : DOCX FA 40,9 p. (`enrichi-21p/Formation-08/FA/F08-Partie-08-Etude-Industrielle-Mise-Echelle-Diagnostic-FA.docx`), deck FA 25 diapositives (`decks_f08_p08_fa.py`, `sources/Formation-08/F08-Partie-08-deck-FA.json`), PPTX FA (`presentations/F08-Partie-08-Etude-Industrielle-Mise-Echelle-Diagnostic-FA.pptx`, 0 alerte). Relecture intégrale du FA non faite ; écart de 2 500 car. par rapport à la cible 109 000.
- F08 P08 FA relue intégralement (2026-10-27) : corrections de contenu (section 25 volume, section 9, annexe A, H2, AB formules et sens P/V, AD renvoi, V.2 numéro d'écart et renvoi, Z titre en persan, section 69, sources ISO 22716 reformulées). DOCX FA reconstruit ; deck FA inchangé (à réajuster si textes diffèrent).
- F08 P08 FA terminée : texte 108 933 caractères (41,9 p.), annexes AE (abréviations) et AF (modèle de décision) ajoutées ; DOCX FA reconstruit. Deck FA (25 diapositives) et PPTX FA (0 alerte) à jour pour la version précédente du texte (le deck ne reprend pas les corrections de contenu).
- F09 : plan d'enrichissement créé (sources/Formation-09/PLAN-F09.md). Huit parties de 1 h, cible 21 p. chacune. Aucune partie enrichie encore. Début : partie 01 FR.
- F09 P01 FR : rédigée (sources/Formation-09/F09-Partie-01-Mousse-Interfaces-Foamabilite-Nettoyage-FR.md ; DOCX enrichi-21p/Formation-09/FR/). Sections 1 à 19, ≈ 21 p. Références : ASTM D1173 et ISO 696 vérifiées ; Ross & Miles 1941, Rosen & Kunjappu 2012, Exerowa & Kruglyakov 1998 à vérifier (marqués).
- F09 P01 FA : traduction complète + annexes FA-only (ض, آ à ش), 20,9 p. DOCX enrichi-21p/Formation-09/FA/. Source : sources/Formation-09/F09-Partie-01-...-FA.md.
- F09 P01 : decks FR et FA (24 diapositives, script decks_f09_p01.py), PPTX FR et FA dans presentations/ (0 alerte). Partie 01 complète (FR, FA, decks, PPTX). Reste : F09 P02 à P08.
- F09 P02 FR : texte complet (sections 1 à 20, annexes FR non ajoutées), source `sources/Formation-09/F09-Partie-02-Lire-Matieres-SCAA-Glucoside-Aloe-FR.md`, DOCX `enrichi-21p/Formation-09/FR/`, 6 744 à 7 542 mots selon le compte, 20,9 p. au build. Calculs vérifiés (SCAA 12 % actif à 30 % = 40,0 g ; glucoside 2 % à 60 % = 3,3 g ; total commercial 43,8 g ; 18,5 % de surestimation si 32 % au lieu de 27 % ; mélange 8 % SCAA + 2 % glucoside = 30,0 g ; concentration 6,1 g/100 mL). FR validé avant FA.
- F09 P02 FA : traduction complète des sections 1 à 20, puis annexes FA-only آ à ک (dont tableau de conversion, calculs, cas résolu, grille de rapport). Source `sources/Formation-09/F09-Partie-02-Lire-Matieres-SCAA-Glucoside-Aloe-FA.md` ; DOCX `enrichi-21p/Formation-09/FA/` ; 20,7 p. au build (cible 21 p. atteinte à quelques dixièmes près, comme P01).
- F09 P02 : decks FR et FA (22 diapositives chacun, `outils/decks_f09_p02.py`), PPTX dans `presentations/` (`F09-Partie-02-Matieres-Premieres-SCAA-Glucoside-Aloe-FR.pptx` et `-FA.pptx`), 0 alerte à `check_pptx.py`.
- F09 P02 : points ouverts à trancher ou vérifier avant usage : INCI et CAS du glucoside et de SCAA ; pH et grades des matières (exemples uniquement) ; CosIng et articles REACH marqués « à vérifier » dans la bibliographie.
- F09 : reste P03 à P08 (plan dans `sources/Formation-09/PLAN-F09.md`).
- F09 P03 FR : texte complet (sections 1 à 20), source `sources/Formation-09/F09-Partie-03-Concevoir-Trois-Bases-Moussantes-FR.md`, DOCX `enrichi-21p/Formation-09/FR/`, 20,6 p. au build. Prototypes A (SCAA 20,0 g), B (glucoside 10,0 g), C (14,0 g SCAA + 3,0 g glucoside) pour 6,0 g d'actif ; lot 250 g (50,0 / 25,0 / 35,0 + 7,5 g) ; écart de fraction 28 à 32 % = ±6,7 % d'actif ; 25 °f = 250 mg/L CaCO₃ (définition usuelle à confirmer).
- F09 P03 FA : traduction complète des sections 1 à 20, annexes FA-only آ à ی (dont tableau d'unités, calculs, gabarit de fiche de mesure, scénarios d'erreur, grille de sensibilité, critères d'acceptation). Source `sources/Formation-09/F09-Partie-03-Concevoir-Trois-Bases-Moussantes-FA.md`, DOCX `enrichi-21p/Formation-09/FA/`, 20,6 p. au build.
- F09 P03 : decks FR et FA (24 diapositives chacun, `outils/decks_f09_p03.py`), PPTX `presentations/F09-Partie-03-Concevoir-Trois-Bases-Moussantes-FR.pptx` et `-FA.pptx`, 0 alerte. Points ouverts : texte intégral de ASTM D1173 (volumes, hauteur de chute) à vérifier ; ISO 696 et pages de Ross & Miles (1941) à vérifier ; annexe V de 1223/2009 à vérifier sur la version en vigueur ; grade du glucoside (60 %) à confirmer.
- F09 P04 FR : texte complet (sections 1 à 20 ; ajouts 4.5, 7.6, 8.6, 12.8, exercices 8 à 11, questions 13 et 14, réponses 5 de la discussion), source `sources/Formation-09/F09-Partie-04-Fabrication-pH-Viscosite-FR.md`, DOCX `enrichi-21p/Formation-09/FR/`, 20,5 p. au build. Coquille corrigée section 16 (« d'agents de surface »).
- F09 P04 FA : traduction complète des sections 1 à 20 et annexes FA-only آ à س (tableau d'unités, calculs complémentaires, gabarit de fiche, analyse de la série de sel, lecture de fiche fournisseur, erreurs fréquentes, modèle de discussion, rôles, suivi du pH dans le temps, comparaison de deux ordres, matériel et carte de référence). Source `sources/Formation-09/F09-Partie-04-...-FA.md`, DOCX `enrichi-21p/Formation-09/FA/`, 20,6 p.
- F09 P04 : decks FR et FA (28 diapositives chacun, `outils/decks_f09_p04.py`), PPTX `presentations/F09-Partie-04-Fabrication-pH-Viscosite-FR.pptx` et `-FA.pptx`, 0 alerte. Points à vérifier avant usage externe : ISO 3219 (périmètre cosmétique), ISO 4316 (numéro, statut), Barnes/Hutton/Walters 1989 et Rosen/Kunjappu 2012 (pagination), plage 10–90 % de couple (dans la notice de l'appareil), ISO 22716 (contenu non contrôlé), gamme de pH du grade (exemple).
- F08 P07 : « goutte de 1 µm » tranchée : **rayon 1 µm (diamètre 2 µm)** ; v = 2 Δρ g r² / (9η) ≈ 2,6 × 10⁻⁹ m/s, valeur inchangée. Corrigé dans FR, FA, deck FR/FA. Deck, PPTX et DOCX FR/FA régénérés (0 alerte).
- F08 P08 FA : deck JSON, PPTX FA et DOCX FA régénérés depuis les sources relues (25 diapositives, 0 alerte).
- Références vérifiées (sources FR et FA de P01, P02, P03) : ASTM D1173-23 (version en vigueur, lectures 0, 1, 3, 5 min) ; ISO 696:1975 (fiche consultée, confirmée 2019) ; Ross & Miles 1941 (Oil & Soap 18 (5) : 99–102, DOI 10.1007/BF02545418) ; annexe V 1223/2009 (liste ECHA, version modifiée par le règlement (UE) 2026/78) ; REACH art. 31 et annexe II (fiche de données de sécurité) ; CosIng (adresse actuelle single-market-economy.ec.europa.eu) ; SEPPIC PROTEOL APL EF (fiche Knowde : anionique, sans sulfate, sans conservateur).
- Glucoside (P03) : 60 % est une valeur courante des fiches fournisseurs ; des grades de 50 à 65 % existent. Texte reformulé : « valeur courante, la fiche du grade utilisé fait foi ». Calculs inchangés.
- Restent non vérifiés : pagination de Rosen & Kunjappu (2012) et d'Exerowa & Kruglyakov (1998) ; texte intégral de ASTM D1173 (détails de méthode) ; teneur de la poudre d'aloe.
- F09 P05 FR : texte complet (sections 1 à 20), source `sources/Formation-09/F09-Partie-05-Mesurer-Mousse-Tester-Pompe-FR.md`, DOCX `enrichi-21p/Formation-09/FR/`, 7 134 mots, 20,9 p. Données simulées cohérentes avec P02 et P03 (A, B, C ; pompe 45 mL et 60 mL).
- F09 P05 FA : traduction complète des sections 1 à 20 et annexes FA-only آ à ق (tableau d'unités, calculs complémentaires, gabarit de fiche, comparaison ASTM et ISO, exercices corrigés, contrôle qualité, erreurs, protocole pas à pas, cas comparatif, quiz, note pour le formateur, références vérifiées, formulations de rapport, synthèse des chiffres). Source `sources/Formation-09/F09-Partie-05-Mesurer-Mousse-Tester-Pompe-FA.md`, DOCX `enrichi-21p/Formation-09/FA/`, 21,3 p. au build.
- F09 P05 : decks FR et FA (33 diapositives chacun, `outils/decks_f09_p05.py`), PPTX `presentations/F09-Partie-05-Mesurer-Mousse-Tester-Pompe-FR.pptx` et `-FA.pptx`, 0 alerte. Décision simulée : B retenu pour la tenue en eau dure ; C alternative si la pompe est prioritaire (répétitions en eau dure et pompe de B à mesurer).
- F09 P05 : à vérifier avant usage externe : texte intégral ASTM D1173-23 (volumes, hauteur de chute), norme de l'eau d'essai 25 °f, pagination de Rosen & Kunjappu (2012) et d'Exerowa & Kruglyakov (1998).
- F09 P04 : `decks_f09_p04.py` s'exécute (28 diapositives FR et FA, JSON et PPTX régénérés, 0 alerte). Annexe FA ع ajoutée (fiche de vérification avant ثبت pH et گرانروی) ; FA P04 à 21,0 p. FR P04 à 20,5 p. DOCX FR et FA reconstruits et copiés dans `présentation/`.
- F09 P06 FR : texte complet (sections 1 à 20 ; ajouts 4.5, 6.5, 7.4, 9.1 et exercices 5 à 8 de la section 13), source `sources/Formation-09/F09-Partie-06-Douceur-Rincage-Sensoriel-FR.md`, DOCX FR 20,4 p. (sections 4.5, 6.5, 7.4, 9.1 ajoutées) Données simulées (tableaux 2 et 3 de la section 10) ; décision simulée : B retenu pour la comparaison de laboratoire.
- F09 P06 FA : traduction complète des sections 1 à 20 et annexes FA-only آ à ف (conversions, calculs, fiche de relevé, méthodes, glossaire d'abréviations, exemples de gabarits, dossier d'analyse, cartes de décision, etc.). Source `sources/Formation-09/F09-Partie-06-Douceur-Rincage-Sensoriel-FA.md`, DOCX FA 21,0 p. ; cyrillique parasite nettoyé.
- F09 P06 : decks FR et FA (26 diapositives chacun, `outils/decks_f09_p06.py`, réécrit proprement), PPTX `presentations/F09-Partie-06-Douceur-Rincage-Sensoriel-FR.pptx` et `-FA.pptx`, 0 alerte. À vérifier avant usage externe : OECD TG 439 (numéro, version, seuil), ISO 4121 (titre, statut), article de 1223/2009 sur l'animal et les allégations.
- F09 P06 FR : le DOCX mesure 20,4 p., en deçà de la cible de 21 p. Le message du commit 9671020 annonçait 21,1 p. : chiffre antérieur, périmé. Rattrapage à faire avec un ajout substantiel, sans remplissage.
- F09 P07 FR : texte complet (sections 1 à 20 ; ajouts 4.5 page de garde, 8.5 résultat au seuil, compléments 2.3, 7.3 et 11.4), source `sources/Formation-09/F09-Partie-07-Travaux-Pratiques-BPL-Comparaison-FR.md`, DOCX FR `enrichi-21p/Formation-09/FR/`, 21,0 p. au build (7 184 mots). Incohérence « goutte de 1 µm » tranchée : rayon 1 µm (Ø 2 µm) ; décision D-01/D-02 conservée. Commit `bbb2204`.
- F09 P07 FA : traduction complète des sections 1 à 20 et annexes FA-only (modèle de protocole, grille de relecture, feuille de calcul, conversions, exemple de rapport, fiche de déviation, fiche de signature, récit de séance, ALCOA, questions pour le formateur), source `sources/Formation-09/F09-Partie-07-Travaux-Pratiques-BPL-Comparaison-FA.md`, DOCX FA `enrichi-21p/Formation-09/FA/`, 21,0 p. au build (9 630 mots). Annexes FA-only sourcées ou marquées « à vérifier » (ALCOA et FDA 2018 : marqué non lu). Commit `4ba597f`.
- F09 P07 : decks FR et FA (26 diapositives chacun, `outils/decks_f09_p07.py`), PPTX `presentations/F09-Partie-07-Travaux-Pratiques-BPL-Comparaison-FR.pptx` et `-FA.pptx`, 0 alerte. À vérifier avant usage externe : OCDE (version des principes BPL), ISO/IEC 17025 (contenu), ISO 22716 (contenu non contrôlé), ASTM D1173-23 (texte intégral), 1223/2009 (articles sur la responsabilité).
- F09 P06 : section 7.5 (« Quand le panel ne suffit pas ») ajoutée en FR et FA ; DOCX FR 21,6 p., FA 21,3 p. Decks P06 régénérés avec la diapositive 7.5 (27 diapositives FR et FA, 0 alerte).
- F09 P08 FR : texte complet (sections 1 à 20, ajouts 2.4, 4.4, 5.5, 6.6, 8.6, 10.5, 12.5), source `sources/Formation-09/F09-Partie-08-Cas-Industriel-Diagnostic-Evaluation-FR.md`, DOCX FR `enrichi-21p/Formation-09/FR/`, 21,0 p. au build (7 171 mots). Données simulées (lots L1, P1, P2 ; essais E1 à E3, répétitions). Cas fictif.
- F09 P08 FA : traduction complète des sections 1 à 20 et annexes FA-only (cinq annexes : برگه‌ی مرجع پرشده, ارزیابی تغییر, جدول تبدیل‌ها, گزارش انتقال, نقشه‌ی زمانی, روش‌شناسی ; puis فیش دسته، تحلیل E1–E3، الگوی گزارش، ماتریس خطر، واژگان، پرسش‌های مربی، پروتکل دمای پایان افزودن، بررسی گزینه‌ها). Source `sources/Formation-09/F09-Partie-08-Cas-Industriel-Diagnostic-Evaluation-FA.md`, DOCX FA `enrichi-21p/Formation-09/FA/`. **Mise à niveau : 21,0 p. au build** par ajout d'annexes substantielles FA-only : ظ (étude de stabilité simulée à 5, 25 et 40 °C, avec calculs, décision et limites) et ع (exercice d'analyse de dépôt incomplet, avec corrigé et note formateur).
- F09 P08 : decks FR et FA (30 diapositives chacun, `outils/decks_f09_p08.py`), PPTX `presentations/F09-Partie-08-Cas-Industriel-Diagnostic-Evaluation-FR.pptx` et `-FA.pptx`, 0 alerte. À vérifier avant usage externe : ISO 22716:2007 (contenu), 1223/2009 (articles sur l'évaluation de sécurité), requirements de stabilité (protocole séparé).
- F09 : **P01 à P08 rédigées (FR et FA) à 21 p. au build.** Reste à faire : validation des lots F09 ; vérification des sources externes listées ci-dessus ; decks P08 à régénérer si le texte FA est modifié.

## Formation 10 — Silicones et émollients volatils (10 h, 8 parties de 1 h 15, cible 26 p. par partie)

Ordre : FR de chaque partie, validation du FR, puis FA, décks et PPTX. Formation 09 terminée (huit parties FR et FA, décks et PPTX, dont P08 FA à 21,0 p.).

- F10 P01 FR : texte de 8 842 mots, DOCX de 25,9 p. (cible 26), sources dans `_pilotage/sources/Formation-10/F10-Partie-01-Films-Silicones-Volatilite-Sensoriel-FR.md`, DOCX dans `enrichi-21p/Formation-10/FR/`. Sources vérifiées pour les chiffres du D5 (SCCS/1549/15, Mackay et al. 2015, ECHA, Health Canada) et pour les données de viscosité et de masse volumique des diméthicones (The Cosmetic Chemist). Marqueurs « À DOCUMENTER » : 6 (ISO 13299, texte réglementaire D4/D5/D6, année CIR, numéros de normes de caractérisation, auteurs de l'article d'évaporation).
- Reste F10 : P01 FA, décks et PPTX de P01 ; P02 à P08 FR puis FA, décks, PPTX.
- Statut F09 P08 : complet (FR et FA, décks FR/FA 30 diapositives, PPTX 0 alerte, DOCX FA 21,0 p.), vérifié au 27/10/2026.
- **F08 : fermée** (vérification du 27/10/2026). 8 parties : DOCX FR et FA, 16 PPTX (0 alerte), décks JSON FR/FA. Correction ce jour : pagination de Griffin 1954 (J. Soc. Cosmet. Chem. 5 : 249–256) vérifiée et reportée dans les bibliographies FR et FA de P01 ; CAS du Cetearyl Glucoside (246159-33-1) et du PGPR (29894-35-7) confirmés par plusieurs sources (P02 : le texte FR indique encore « à confirmer sur fiche » et doit être mis à jour à la prochaine relecture).
- **F10 P01 FA** : texte complet (9 sections et 15 sections du plan, annexes FA-only الف à غ et ف), `sources/Formation-10/F10-Partie-01-Films-Silicones-Volatilite-Sensoriel-FA.md`, DOCX `enrichi-21p/Formation-10/FA/` à **25,2 p.** (FR 25,9 p.). Annexe ض corrigée (valeurs de temps 6,3 min et 13,5 min).
- **F10 P01 décks** : `_pilotage/outils/decks_f10_p01.py` → `sources/Formation-10/F10-Partie-01-deck-{FR,FA}.json` (30 diapositives chacun). PPTX `presentations/F10-Partie-01-Films-Silicones-Volatilite-Sensoriel-{FR,FA}.pptx`, `check_pptx.py` 0 alerte.
- **F10 : reste P02 à P08** (FR, FA, décks, PPTX), dans l'ordre FR → validation → FA.

### F10 P02 — Trois matières de référence (diméthicone, C15-19 alkane, HEO)

- **F10 P02 FR** : validé par l'utilisateur (« Je valide et continue »). Source `sources/Formation-10/F10-Partie-02-Trois-Matieres-Reference-FR.md`, DOCX `enrichi-21p/Formation-10/FR/` : **7 739 mots, 22,6 p.** (cible 26 p. pour 1 h 15 ; minimum 21 p. respecté). Sections 1 à 16, annexes incluses dans les sections 4.4, 4.5, 5.6, 6.5, 6.6, 7.1, 8.1, 9.1, 10.2, 10.3, 11.1, 12.1 à 12.3.
- **F10 P02 FA** : traduction complète des sections 1 à 16, puis annexes FA-only الف à ح (tableau de conversions, fiche de vérification sensorielle, calculs complémentaires, lot non conforme, exemples chiffrés marqués « نمونهٔ آموزشی », واژه‌نامه, parcours d'apprentissage). Source `sources/Formation-10/F10-Partie-02-Trois-Matieres-Reference-FA.md`, DOCX `enrichi-21p/Formation-10/FA/` : **9 586 mots, 21,2 p.** (minimum 21 p. atteint, sans remplissage : annexes procédurales et calculs vérifiés).
- **F10 P02 décks** : `outils/decks_f10_p02.py` → `sources/Formation-10/F10-Partie-02-deck-{FR,FA}.json` (33 diapositives chacun). PPTX `presentations/F10-Partie-02-Trois-Matieres-Reference-{FR,FA}.pptx`, `check_pptx.py` 0 alerte.
- **Points à vérifier avant publication externe (P02)** : pression de vapeur (0,04 et 0,08 Pa) et point d'éclair 135 °C du L19 ; indice de réfraction 1,434 du L19 ; CAS 64741-76-0 ; plages de spécification du CoA HEO (table 4) ; libellé en vigueur de l'entrée 875 ; année et pages du CIR méthicones 2003 (réf. 17) ; CAS de l'HEO (trois valeurs citées) ; composition détaillée de la fiche fournisseur HEO (réf. 10).
- **Écart P02 FR** : 22,6 p., sous la cible de 26 p. pour 1 h 15 ; accepté à la validation FR.
- Reste F10 : P03 à P08 (FR puis validation, FA, décks, PPTX).

### F10 P03 — Quatre mélanges sensoriels à partir de trois matières

- **F10 P03 FR** (validé par l'utilisateur) : texte complet, sections 1 à 16 avec sous-sections 3.1, 4.1, 4.2, 5.1, 6.5, 7.4, 7.5, 8.2, 9.1, 10.2, 10.3, 11.1, 12.2, 12.3, 13.1, glossaire complémentaire. Source `sources/Formation-10/F10-Partie-03-Quatre-Melanges-Sensoriels-FR.md`, DOCX `enrichi-21p/Formation-10/FR/` : **7 280 mots, 21,3 p.** (minimum 21 p. pour 1 h ; cible 26 p. non atteinte).
- Quatre mélanges à phase de 12 g : A (100 % diméthicone), B (100 % alcane L15), C (L19 + HEO, 50/50), D (tiers). Densités idéales 0,965 / 0,785 / 0,819 / 0,862 g/cm³ (hypothèse de mélange idéal, à vérifier). Toutes les données de panel de la partie sont **fictives** et étiquetées comme telles.
- **Points à vérifier avant publication** : références 18 à 20 (ISO 4121:2023, ISO 5492:2008, méthode de test de données appariées) ; statut et année exacts ; quantité d'application de 0,10 g (valeur pédagogique, à fixer par le protocole) ; hypothèses du tableau 5 et de la matrice 5 bis (à confirmer par panel).
- **F10 P03 FA** : traduction persane complète (sections 1 à 16) plus onze annexes persanes (glossaire trilingue, fiche de calcul 500 g, balayage HEO/L19, bilan des chiffres, modèle de compte rendu, erreurs courantes, notes de terminologie). Source `sources/Formation-10/F10-Partie-03-Quatre-Melanges-Sensoriels-FA.md`, DOCX `enrichi-21p/Formation-10/FA/` : **9 850 mots, 21,2 p.** Les annexes ne figurent pas dans le FR ; leurs chiffres sont recalculés et vérifiés.
- **F10 P03 décks** : `sources/Formation-10/F10-Partie-03-deck-{FR,FA}.json` (générateur `outils/decks_f10_p03.py`) ; PPTX `presentations/F10-Partie-03-Quatre-Melanges-Sensoriels-{FR,FA}.pptx`, 42 diapositives chacun, 0 alerte (FA en RTL).
- Corrections relevées en relisant le FR : texte persan parasite retiré de la section 7.1.
- Point ouvert : la densité de B (0,785 g/cm³) est celle de l'alcane L19 ; la densité du L15 n'est pas donnée dans la partie 02. Le calcul de B utilise donc une valeur à confirmer (ou à remplacer par la fiche du L15).

### F10 P04 — Incorporer les émollients dans une émulsion O/E et E/H

- **F10 P04 FR** (validé par l'utilisateur) : 16 sections, dont 2.1, 3.1, 3.2, 4.1, 5.1 à 5.3, 6.1, 7.1, 8.1 à 8.3, 9.1 à 9.3, 10.1, 11, 12.1 à 12.3, 13.1, 13.2, glossaire, bibliographie. Source `sources/Formation-10/F10-Partie-04-Incorporation-Emollients-OW-WO-FR.md`, DOCX `enrichi-21p/Formation-10/FR/` : **7 250 mots, 21,2 p.**
- Sources vérifiées : règlement (UE) 2024/1328, entrée 70 de l'annexe XVII (D4, D5, D6 à 0,1 %) ; dates d'application D4/D5 en rinçage (31 janvier 2020) et sans rinçage (6 juin 2027) selon les analyses publiées, à confirmer sur le texte officiel ; HLB de Griffin (1949) et plages d'usage E/H (3–6) et O/E (8–16).
- Points à vérifier : pagination exacte de Griffin 1949 ; plages de températures (70–75 °C) et de phase grasse (5–30 % O/E, 20–60 % E/H) présentées comme ordres de grandeur ; valeurs de HLB requis non reprises ; données de stabilité entièrement fictives et étiquetées.
- **F10 P04 FA** : traduction persane complète des sections 1 à 16 (sous-sections incluses) plus annexes persanes الف à ط (glossaire trilingue, fiche 500 g, balayage de la phase grasse de 10 à 30 %, bilan des chiffres, comparaison O/E–E/H, vérification réglementaire D4/D5/D6, modèle de compte rendu, erreurs courantes, tableau des chiffres clés, note pour le formateur). Source `sources/Formation-10/F10-Partie-04-Incorporation-Emollients-OW-WO-FA.md` (54 687 caractères bruts, 21,0 p. selon le standard), DOCX `enrichi-21p/Formation-10/FA/` : **9 527 mots, 21,0 p.** Chiffres recalculés et contrôlés contre le tableau 9 et les calculs 1, 2, 10 et 11 du texte.
- **F10 P04 décks** : `outils/decks_f10_p04.py` → `sources/Formation-10/F10-Partie-04-deck-{FR,FA}.json` (43 diapositives chacun). PPTX `presentations/F10-Partie-04-Incorporation-Emollients-OW-WO-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- Points restants P04 : pagination de Griffin 1949 ; dates REACH à confirmer sur le texte officiel ; densité de l'émulsifiant (0,950 g/cm³) supposée.

### F10 P05 — Procédé : ajout à froid et maîtrise de l'air

- **F10 P05 FR** (validé par l'utilisateur) : 16 sections, sous-sections 2.1, 2.2, 2.3, 3.1, 3.2, 4.1 à 4.3, 5.1 à 5.4, 6.1 à 6.3, 7.1 à 7.3, 8.1 à 8.5, 9.1 à 9.3, 10.1, 11, 12.1 à 12.3, 13.1, 13.2, glossaire, bibliographie. Source `sources/Formation-10/F10-Partie-05-Procede-Ajout-Froid-Maitrise-Air-FR.md`, DOCX `enrichi-21p/Formation-10/FR/` : **7 268 mots, 21,3 p.** (minimum 21 p. atteint ; cible 26 p. non atteinte).
- Points de sourçage : D4 175 °C (SCCS/1241/10) ; D5 210 °C (SCCS/1549/15) ; D6 245 °C (PMC11187014) ; plages de vide tirées de documentation d'équipementiers, marquées [À DOCUMENTER] ; température d'ajout de 40 °C = exemple pédagogique.
- Calculs : vitesse de refroidissement 2,0 °C/min ; fraction d'air 8 % (densité 0,92) ; perte de D5 4,62 % (fictif) ; pycnomètre 0,918 g/cm³ ; remplissage 92 g pour 100 mL à 0,92.
- **Correction P04** : les renvois « partie 05 : stabilité » ont été corrigés (texte FR, FA et décks) : la partie 05 traite du procédé ; la stabilité est en partie 07.
- **F10 P05 FA** : traduction persane complète des sections 1 à 16 (sous-sections incluses) plus annexes persanes الف à ظ (glossaire trilingue, fiche 500 g, tableau de conversion masse/volume, vérification des chiffres, modèle de compte rendu, calendrier, questions de révision, exercices complémentaires, erreurs courantes). Source `sources/Formation-10/F10-Partie-05-Procede-Ajout-Froid-Maitrise-Air-FA.md` (55 937 caractères bruts, 21,5 p. selon le standard), DOCX `enrichi-21p/Formation-10/FA/` : **10 179 mots, 21,5 p.**
- **F10 P05 décks** : `outils/decks_f10_p05.py` → `sources/Formation-10/F10-Partie-05-deck-{FR,FA}.json` (47 diapositives chacun). PPTX `presentations/F10-Partie-05-Procede-Ajout-Froid-Maitrise-Air-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- Points restants P05 : source académique pour les plages de vide (équipementiers) ; température de référence d'ajout des actifs ; temps de repos recommandé ; méthode de dosage de l'actif (exemple 9.1) ; auteurs et année de PMC11187014 (D6).
### F10 P06 — Évaluer la glisse, la brillance et le résidu

- **F10 P06 FR** (validé par l'utilisateur après extension) : 16 sections, sous-sections 2.1 à 2.3, 3.1 à 3.3, 4.1 à 4.5, 5.1 à 5.6, 6.1 à 6.4, 7.1 à 7.6, 8.1 à 8.8, 9.1 à 9.8, 10 (dix pièges), 11, 12 (exercices 1 à 6), 13, glossaire, bibliographie, synthèse. Source `sources/Formation-10/F10-Partie-06-Evaluation-Glisse-Brillance-Residue-FR.md` (9 330 mots bruts, 53 295 caractères), DOCX `enrichi-21p/Formation-10/FR/` : **9 033 mots, 26,4 p.** (cible 26 p. atteinte).
- **F10 P06 FA** : traduction persane des sections 1 à 16, avec les mêmes chiffres et renvois. Source `sources/Formation-10/F10-Partie-06-Evaluation-Glisse-Brillance-Residue-FA.md` (54 615 caractères bruts, **21,0 p.** selon le standard de 2 600 caractères par page), DOCX `enrichi-21p/Formation-10/FA/` : **10 139 mots, 21,0 p.** Le FA a été complété de paragraphes explicatifs (sans nouveau chiffre ni nouvelle source) pour atteindre le minimum.
- **Historique** : le FR initial (7 736 mots, 22,6 p.) a été validé. Le FA initial (37 622 caractères, 14,5 p.) était insuffisant ; l'utilisateur a choisi d'étendre FR et FA ensemble. Le FR étendu (ajouts : charge et vitesse, répétabilité, carré latin, intervalles de confiance, taille d'effet, cas 8, exercices 4 à 6) a été revalidé.
- **Correction statistique** : le test est apparié (même panel de dix évaluateurs pour toutes les formules) ; seuil bilatéral 5 % à 9 ddl = 2,26. Résultats : A−B t = 7,65 ; A−C t = 3,86 ; A−D t = 1,46 ; C−D t = −1,00. Le test à deux échantillons (3,08 pour A−C) n'est pas utilisé.
- **F10 P06 décks** : `outils/decks_f10_p06.py` → `sources/Formation-10/F10-Partie-06-deck-{FR,FA}.json` (39 diapositives chacun). PPTX `presentations/F10-Partie-06-Evaluation-Glisse-Brillance-Residue-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- Données de panel et de brillance : fictives, étiquetées dans le texte et les décks.

### F10 P07 — Stabilité, cycles thermiques et BPL

- **F10 P07 FR** (validé par l'utilisateur) : 16 sections, sous-sections 2.1 à 2.4, 3, 4.1 à 4.4, 5.1 à 5.5, 6.1 à 6.5, 7.1 à 7.3, 8.1 à 8.5, 9.1 à 9.6 (quatre cas, cinq exercices, cas 5), 10 (douze pièges), 11 (modèle de plan), 12.1 à 12.5, 13 (corrigés et huit questions), glossaire, bibliographie, synthèse. Source `sources/Formation-10/F10-Partie-07-Stabilite-Cycles-Thermiques-BPL-FR.md` (8 107 mots bruts), DOCX `enrichi-21p/Formation-10/FR/` : **8 130 mots, 23,8 p.** (minimum 21 p. atteint ; cible 26 p. non atteinte).
- **F10 P07 FA** : traduction persane des sections 1 à 16, avec les mêmes chiffres et renvois, complétée de passages explicatifs (grille de rédaction, fiches de contrôle, chiffrages pas à pas, plan rempli, gestion d'un client) sans nouveau chiffre ni nouvelle source. Source `sources/Formation-10/F10-Partie-07-Stabilite-Cycles-Thermiques-BPL-FA.md` (54 666 caractères bruts, **21,0 p.**), DOCX `enrichi-21p/Formation-10/FA/` : **9 708 mots, 21,0 p.**
- **F10 P07 décks** : `outils/decks_f10_p07.py` → `sources/Formation-10/F10-Partie-07-deck-{FR,FA}.json` (43 diapositives chacun). PPTX `presentations/F10-Partie-07-Stabilite-Cycles-Thermiques-BPL-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).

### F10 P08 — Cas industriel, diagnostic et évaluation

- **F10 P08 FR** (validé par l'utilisateur) : 16 sections, calculs 1 à 9, cas 1 à 3, exercices 1 à 5 (corrigés en 13.1), tables 1 à 8, glossaire, bibliographie, synthèse. OCDE et CIR retirés de la bibliographie ; Cosmetics Europe et ISO/TR 18811 cités en 11.2. Source `sources/Formation-10/F10-Partie-08-Cas-Industriel-Diagnostic-Evaluation-FR.md` (8 439 mots bruts), DOCX `enrichi-21p/Formation-10/FR/` : **8 336 mots, 24,4 p.** (cible 26 p. non atteinte ; minimum 21 p. atteint).
- **F10 P08 FA** : traduction persane des sections 1 à 16, avec les mêmes chiffres et renvois, complétée de passages explicatifs sans nouveau chiffre ni nouvelle source (tableau de surveillance 4٫4, sensibilité du HLB au dosage 7٫4, données de procédé 6٫6, ordre de revue des matières 8٫4, exercice de groupe 9٫5, modèle de rapport 11٫4, plan de suivi 12٫6). Source `sources/Formation-10/F10-Partie-08-Cas-Industriel-Diagnostic-Evaluation-FA.md` (54 627 caractères bruts, **21,01 p.**), DOCX `enrichi-21p/Formation-10/FA/` : **9 665 mots, 21,0 p.** Les ajouts FA ne figurent pas dans le FR : parité à trancher (même point qu'en P07).
- **F10 P08 décks** : `outils/decks_f10_p08.py` → `sources/Formation-10/F10-Partie-08-deck-{FR,FA}.json` (57 diapositives chacun). PPTX `presentations/F10-Partie-08-Cas-Industriel-Diagnostic-Evaluation-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points à documenter P08** : seuils [À DOCUMENTER] (fraction d'air, D50, limite de séparation 5 % pour lot de transition) ; HLB 10,6 et 6,0 et densité théorique 0,98 g/cm³ fictifs ; teneur D4/D5/D6 du lot de matière (résultat fournisseur) ; références Cosmetics Europe 2004, ISO/TR 18811:2018, IFSCC n° 2, ISO 13299:2016, ISO 22716:2007, règlement 2024/1328 (dates à confirmer), Safic-Alcan / Griffin 1949 (pagination à vérifier).
- **F10 : formation 10 terminée (P01 à P08)** au plan source (8 parties). Synthèse : 8 parties FR et FA, décks et PPTX, cibles de pagination tenues au minimum de 21 p. ; parités FR/FA à trancher pour P03, P07 et P08 (annexes FA-only).

### F11 P01 — Architecture des siloxanes et conditionnement

- **Lot F07 à F10 validé** par l'utilisateur (ton et densité) avant de commencer F11.
- **Format F11 décidé par l'utilisateur : texte structuré** (et non script oral). Le script source (`présentation/Formation-11-…/FR/F11-Partie-01-Scripts-…-FR.docx`, 1 055 mots) a servi de plan, et les timecodes du script ont été repris comme déroulé de séance.
- **F11 P01 FR** (validé) : `sources/Formation-11/F11-Partie-01-Architecture-Siloxanes-Conditionnement-FR.md`, DOCX `enrichi-21p/Formation-11/FR/` : **7 681 mots, 22,5 p.** Sections 1 à 4, atelier, trois cas, calculs 1 à 3 (hypothèses), erreurs, questions, déroulé, traçabilité, compte rendu, glossaire, synthèse.
- **F11 P01 FA** (validé avec ses annexes) : traduction persane des sections 1 à 4 et des cas, plus annexes FA-only (lexique bilingue, fiche de lecture de fiche fournisseur, grille des trois questions, exercices 6 à 10, cas de rapport rempli, réponses au fournisseur, tableau de décision rapide, questions de groupe, liste de vérification, phrases clés, quiz, annexe d'autoévaluation). Ces annexes ne figurent pas dans le FR et ne contiennent aucun chiffre ni source nouveau. Source `sources/Formation-11/F11-Partie-01-Architecture-Siloxanes-Conditionnement-FA.md` (54 624 caractères, **21,01 p.**), DOCX `enrichi-21p/Formation-11/FA/` : **9 419 mots, 21,0 p.**
- **F11 P01 décks** : `outils/decks_f11_p01.py` → `sources/Formation-11/F11-Partie-01-deck-{FR,FA}.json` (35 diapositives chacun). PPTX `presentations/F11-Partie-01-Architecture-Siloxanes-Conditionnement-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points à documenter F11 P01** : durées et seuils de test (aucune valeur de performance n'est présupposée) ; tests de mesure de la friction, de l'adhérence et du rinçage (protocoles internes à définir) ; dates et seuils D4, D5, D6 (règlement 2024/1328, à confirmer sur le texte officiel) ; parité FR/FA à trancher (annexes FA-only).
- Reste F11 : P02 à P08 (FR, validation, FA, validation, décks, PPTX).

### F11 P02 — Matières premières et lecture des dossiers fournisseurs

- **Choix de contenu** : le script officiel (`présentation/Formation-11-…/FR/F11-Partie-02-Scripts-…-FR.docx`) donne trois matières : PEG/PPG-18/18 Dimethicone, Cetyl Dimethicone, Polyglyceryl-6 Polyhydroxystearate. La partie 01 annonçait « diméthicone, alcane, HEO » ; l'utilisateur a choisi le script. Les renvois de la partie 01 (FR et FA) ont été corrigés en conséquence, et les DOCX de la partie 01 régénérés.
- **F11 P02 FR** (validé) : `sources/Formation-11/F11-Partie-02-Matieres-Premieres-Dossiers-Fournisseurs-FR.md`, DOCX `enrichi-21p/Formation-11/FR/` : **7 627 mots, 22,3 p.** Sections 1 à 6, cas 1 à 3, calculs 1 à 3 (valeurs fictives), tableaux 1 à 4, auto-évaluation, exercices 1 à 4, glossaire, déroulé, bibliographie statutée, préparation à la partie 03.
- **Sources vérifiées** : CosIng 57121 (fonction émulsifiante, via bases secondaires) ; CIR 2003 (Cetyl Dimethicone : antimousse ; émollient et occlusif) ; CIR mars 2022 (méthicones, usage aérographe) ; CIR 2023 (acide polyhydroxystéarique, dispersant non tensioactif) ; Fiume et coll. 2023 (esters de polyglycéryl, DOI 10.1177/10915818231174440).
- **F11 P02 FA** (validé, avec annexes FA-only) : `sources/Formation-11/F11-Partie-02-Matieres-Premieres-Dossiers-Fournisseurs-FA.md`, DOCX `enrichi-21p/Formation-11/FA/` : **55 218 caractères, 21,2 p., 9 424 mots**. Le FA traduit les sections du FR ; sans annexes il faisait 14,9 p. Les annexes FA-only (pièces ت à ش : vocabulaire bilingue, questions par matière, fiche d'exemple fictive, tableau de claims, responsabilité de sécurité, questions de discussion, phrases clés, quiz, grille de feedback, exercices 5 à 8, jeux de rôle, auto-évaluation, résumé) ne contiennent ni chiffre ni source nouveaux. **Parité FR/FA à trancher** (même point que la partie 01).
- **F11 P02 décks** : `outils/decks_f11_p02.py` → `sources/Formation-11/F11-Partie-02-deck-{FR,FA}.json` (29 diapositives chacun). PPTX `presentations/F11-Partie-02-Matieres-Premieres-Dossiers-Fournisseurs-{FR,FA}.pptx`, `check_pptx.py` 0 alerte.
- **Points à documenter F11 P02** : revue CIR du Polyglyceryl-6 Polyhydroxystearate précis (non trouvée) et fiche CosIng ; numéros de pagination et de volume des rapports CIR et de l'article Fiume et coll. ; référence 1223/2009 article 19 et REACH article 31 (versions consolidées) ; durée et température de conservation du protocole de dispersion ; inclusion de PEG/PPG-18/18 dans le rapport CIR 2014 des copolymères siloxane (non vérifiée).
- Reste F11 : P03 à P08.
- Références P07 vérifiées : Cosmetics Europe / CTFA (mars 2004, 03/094-MC) ; ISO/TR 18811:2018 (conditions 30 à 50 °C, 1 semaine à 3 mois, 37–40 °C plus réaliste) ; IFSCC monographie n° 2 (gel-dégel, six cycles minimum de −30 °C à ambiante ; trois températures minimum) ; ISO 22716:2007 (fabrication, hors R&D) ; principes OCDE de BPL (ENV/MC/CHEM(98)17, révisés 1997).
- Points à vérifier avant diffusion P07 : référence 2021 sur le protocole de stabilité (titre complet, revue, volume, DOI) ; durées de référence et seuils internes marqués [À DOCUMENTER] ; autres cycles que le gel-dégel standard (non documentés) ; données de suivi, de viscosité et de perte de masse fictives et étiquetées.
- Points restants P06 : méthode normalisée du coefficient de frottement (à documenter) ; éditions en vigueur de ISO 8586, ISO 5496 et ISO 4121 (renvois de ISO 13299 ; à vérifier sur texte officiel) ; plage d'humidité du protocole (à documenter) ; choix du test selon le plan réel d'une étude.

### F11 P03 — Plan comparatif des polymères

- **F11 P03 FR** (validé) : `sources/Formation-11/F11-Partie-03-Plan-Comparatif-Polymeres-FR.md` (8 011 mots bruts), DOCX `enrichi-21p/Formation-11/FR/` : **8 018 mots, 23,4 p.** Sections 1 à 12, calculs 1 à 4 (valeurs réelles d'arithmétique, hypothèses fictives), calcul 5 (données simulées, t = −4,54, ddl 4), tableaux 1 à 3, cas 1 à 3, dix erreurs, auto-évaluation, exercices 1 à 4, glossaire, déroulé 75 min, sources, préparation à la partie 04.
- **F11 P03 FA** (validé) : `sources/Formation-11/F11-Partie-03-Plan-Comparatif-Polymeres-FA.md` (54 641 caractères bruts, **21,02 p.**), DOCX `enrichi-21p/Formation-11/FA/` : **9 657 mots, 21,0 p.** Traduction persane des sections 1 à 12, plus annexes FA-only (A à س : fiche de contrôle, modèle de fiche d'essai, grille de lecture d'un comparatif, exemple complet de réécriture, questions de contrôle, tableau de synthèse, notes pour concepteurs). Ces annexes ne figurent pas dans le FR et ne contiennent ni chiffre ni source nouveaux. **Parité FR/FA à trancher** (même point que P01 et P02).
- **F11 P03 décks** : `outils/decks_f11_p03.py` → `sources/Formation-11/F11-Partie-03-deck-{FR,FA}.json` (34 diapositives chacun). PPTX `presentations/F11-Partie-03-Plan-Comparatif-Polymeres-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points à documenter F11 P03** : méthode normalisée du coefficient de friction [À DOCUMENTER] ; protocole de rinçage et de résidu [À DOCUMENTER] ; éditions en vigueur ISO 8586, ISO 5496, ISO 4121 à confirmer ; seuils de Student tirés d'une table standard, à recontrôler ; données de friction du cas et du calcul 5 étiquetées « simulées ».
- Reste F11 : P04 à P08.

### F11 P04 — Incorporation en O/W, W/O et W/Si ; rôle du pH

- **F11 P04 FR** (validé) : `sources/Formation-11/F11-Partie-04-Incorporation-Emulsions-Role-pH-FR.md`, DOCX `enrichi-21p/Formation-11/FR/` : **9 250 mots, 27,0 p.** Sections 1 à 6 (identification de la phase continue, plan à deux formules, HLB et mélange d'émulsifiants, pH et neutralisation, procédé et sédimentation de Stokes, vérifications de structure), calculs 1 à 5 (calcul 5 : valeurs fictives), tableaux 1 à 7, atelier, cas 1 à 3, dix erreurs, auto-évaluation, exercices 1 à 5, glossaire, déroulé 75 min, sources, préparation P05.
- **F11 P04 FA** (validé) : `sources/Formation-11/F11-Partie-04-Incorporation-Emulsions-Role-pH-FA.md` (54 633 caractères bruts, **21,01 p.**), DOCX `enrichi-21p/Formation-11/FA/` : **9 675 mots, 21,0 p.** Traduction persane des sections 1 à 15, plus annexes FA-only (A à خ : fiche de vérification, modèle de fiche d'essai, tableaux de conversion, pH et moyenne logarithmique, réécriture d'une allégation, liens avec les parties suivantes, questions de contrôle). Ces annexes ne figurent pas dans le FR et ne contiennent ni nouveau chiffre ni nouvelle source. **Parité FR/FA à trancher.**
- **F11 P04 décks** : `outils/decks_f11_p04.py` → `sources/Formation-11/F11-Partie-04-deck-{FR,FA}.json` (41 diapositives chacun). PPTX `presentations/F11-Partie-04-Incorporation-Emulsions-Role-pH-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points à documenter F11 P04** : Griffin 1949 (jalon, pagination) ; HLB du silicone polyéther (grade choisi) et plage de stabilité chimique de ces silicones ; méthode de mesure du pH d'émulsion (dilution, température, étalonnage) ; méthode de distribution de taille des gouttelettes ; plage de neutralisation recommandée par le fournisseur (polymère acide). Valeurs HLB 4,0, 9,0, 8,0, pH, densités et viscosités des calculs : fictives ou théoriques.
- Reste F11 : P05 à P08.

### F11 P05 — Procédé : ajout à froid, maîtrise de l'air

- **F11 P05 FR** (validé) : `sources/Formation-11/F11-Partie-05-Procede-Ajout-Froid-Maitrise-Air-FR.md`, DOCX `enrichi-21p/Formation-11/FR/` : **8 894 mots, 26,0 p.** Sections 1 à 10 (préparation du lot, fiche opératoire, ajout à froid et prédispersion, homogénéisation et repos, dossier de lot, air incorporé, reproductibilité, atelier, trois cas, dix erreurs, auto-évaluation), calculs 1 à 7 (valeurs fictives ou simulées), tableaux 1 à 4, exercices 1 à 5, glossaire, déroulé 75 min, « ce que la partie ne couvre pas », sources, annexes A et B, préparation P06.
- **F11 P05 FA** (validé, avec annexes FA-only) : `sources/Formation-11/F11-Partie-05-Procede-Ajout-Froid-Maitrise-Air-FA.md`, DOCX `enrichi-21p/Formation-11/FA/` : **9 822 mots, 21,3 p.** Traduction persane des sections 1 à 15 et des annexes A et B, plus annexes FA-only (پ à ذ : bilan complet d'une formule 100 g, journal de lot corrigé, calcul sur six lots, erreurs d'unités, questions de groupe, tableau de conversion d'unités, liste de contrôle avant ajout, relevé temps-température, rôle du dossier pour les parties suivantes). Ces annexes ne contiennent aucune source nouvelle ; les chiffres (calculs de contrôle) ont été recalculés. **Parité FR/FA à trancher** (même point que P01 à P04) : le FR est à 26,0 p., le FA à 21,3 p.
- **F11 P05 exercices et calculs** : exercices 1 à 7, calcul 6 (section 6.2) avec n − 1 ; les valeurs de viscosité et de masse volumique sont simulées.
- **F11 P05 décks** : `outils/decks_f11_p05.py` → `sources/Formation-11/F11-Partie-05-deck-{FR,FA}.json` (36 diapositives chacun). PPTX `presentations/F11-Partie-05-Procede-Ajout-Froid-Maitrise-Air-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points à documenter F11 P05** : seuil de coefficient de variation interne pour la viscosité [À DOCUMENTER] ; norme et méthode de mesure de la masse volumique [À DOCUMENTER] ; niveau de vide, durée et température de dégazage [À DOCUMENTER] (plage −0,08 à −0,095 MPa issue de documentation d'équipementiers, non académique) ; fiches fournisseur des grades à demander ; source académique du dégazage.
- Reste F11 : P06 à P08.

### F11 P06 — Évaluer le film sur des substrats définis

- **F11 P06 FR** (validé) : `sources/Formation-11/F11-Partie-06-Evaluer-Film-Substrats-Definis-FR.md`, DOCX `enrichi-21p/Formation-11/FR/` : **8 890 mots, 26,0 p.** Sections 1 à 10 (substrat et dose, échelle sensorielle, mesures instrumentales et leurs limites, lecture des écarts, protocoles tresse et plaque, atelier, trois cas, dix erreurs, auto-évaluation), calculs 1 à 5 (fictifs ou simulés), tableaux 1 à 6, exercices 1 à 6, glossaire, déroulé 75 min, « ce que la partie ne couvre pas », sources, annexes A (fiche d'essai), B (grille de lecture) et C (compte rendu fictif), préparation P07.
- **F11 P06 FA** (validé, avec annexes FA-only) : `sources/Formation-11/F11-Partie-06-Evaluer-Film-Substrats-Definis-FA.md`, DOCX `enrichi-21p/Formation-11/FA/` : **9 923 mots, 21,4 p.** Traduction persane des sections 1 à 15 et des annexes A à C, plus annexes FA-only (D : ordres équilibrés pour trois échantillons ; E : questions de groupe ; F : erreurs de calcul ; G : grille de retour ; H : lexique bilingue ; I : protocole guidé ; J : carte de révision). **Parité FR/FA à trancher** (même point que P01 à P05) : FR 26,0 p., FA 21,4 p.
- **F11 P06 décks** : `outils/decks_f11_p06.py` → `sources/Formation-11/F11-Partie-06-deck-{FR,FA}.json` (37 diapositives chacun). PPTX `presentations/F11-Partie-06-Evaluer-Film-Substrats-Definis-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points à documenter F11 P06** : méthode normalisée du coefficient de friction [À DOCUMENTER] ; protocole de rinçage et de résidu [À DOCUMENTER] ; éditions en vigueur de ISO 8586, ISO 5496, ISO 4121 [À DOCUMENTER] ; plage d'humidité du protocole [À DOCUMENTER]. Toutes les doses, masses, notes et brillances sont fictives ou simulées.
- Reste F11 : P07 et P08.

### F11 P07 — pH, stabilité et traçabilité

- **F11 P07 FR** (validé) : `sources/Formation-11/F11-Partie-07-pH-Stabilite-Tracabilite-FR.md`, DOCX `enrichi-21p/Formation-11/FR/F11-Partie-07-pH-Stabilite-Tracabilite-FR.docx` : **8 811 mots, 25,8 p.** Sections 1 à 11 (conditions et repères publiés, pH et émulsions, compatibilité contenant et perte de masse, traçabilité et fiche d'essai, atelier pH avec tableau 2, trois cas, dix erreurs, exercices, auto-évaluation, glossaire, déroulé 75 min, ce que la partie ne couvre pas, sources, préparation P08), calculs 1 à 5 (fictifs), annexes A (fiche d'essai), B (grille de compatibilité) et C (compte rendu fictif).
- **F11 P07 FA** (validé, avec annexes FA-only) : `sources/Formation-11/F11-Partie-07-pH-Stabilite-Tracabilite-FA.md`, DOCX `enrichi-21p/Formation-11/FA/F11-Partie-07-pH-Stabilite-Tracabilite-FA.docx` : **9 660 mots, 21,2 p.** Traduction persane des sections 1 à 11 et des annexes A à C, plus annexes FA-only (D : ordre des échantillons en enceinte ; E : questions de groupe ; F : erreurs de calcul ; G : liste de contrôle de rapport ; H : lexique bilingue ; I : protocole pH dilué guidé ; J : carte de révision ; K : matrice de décision ; L : rédaction d'une synthèse, avec deux exemples). **Parité FR/FA à trancher** (même point que P01 à P06) : FR 25,8 p., FA 21,2 p.
- **F11 P07 décks** : `outils/decks_f11_p07.py` → `sources/Formation-11/F11-Partie-07-deck-{FR,FA}.json` (44 diapositives chacun). PPTX `presentations/F11-Partie-07-pH-Stabilite-Tracabilite-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points [À DOCUMENTER] F11 P07** : seuils d'acceptation du pH, de la viscosité et de la perte de masse ; méthode de pH dans une émulsion et protocole de dilution validé ; plage d'humidité des conditions de stabilité ; édition et pagination de la monographie IFSCC n° 2 ; ISO/TR 18811 à confirmer ; référence complète de « Designing a Suitable Stability Protocol… » (2021) ; durée d'archivage des échantillons. Toutes les doses, masses, viscosités et pH sont fictifs ou simulés.
- Reste F11 : P08.

### F11 P08 — Cas industriel, diagnostic et décision

- **F11 P08 FR** (validé malgré un dépassement) : `sources/Formation-11/F11-Partie-08-Cas-Industriel-Diagnostic-Decision-FR.md`, DOCX `enrichi-21p/Formation-11/FR/F11-Partie-08-Cas-Industriel-Diagnostic-Decision-FR.docx` : **10 497 mots, 30,7 p.** (cible 26 p. ; dépassement accepté à la validation). Sections 1 à 7 (brief et matrice de cadrage, candidats et pièces fournisseur, prochain test, arbre de diagnostic, lot L-0920 fictif, décision et règle pour le pilote, restitution et limites), atelier modulable (section 8), préparation du pilote (section 9), dix erreurs, exercices, auto-évaluation, glossaire, déroulé 75 min, synthèse des huit parties, ce que la partie ne couvre pas, sources, annexes A (grille de décision), B (fiche candidat) et C (compte rendu fictif).
- **F11 P08 FA** (validé, avec annexes FA-only) : `sources/Formation-11/F11-Partie-08-Cas-Industriel-Diagnostic-Decision-FA.md`, DOCX `enrichi-21p/Formation-11/FA/F11-Partie-08-Cas-Industriel-Diagnostic-Decision-FA.docx` : **9 476 mots, 21,3 p.** Traduction persane des sections 1 à 16 et des annexes A à C, plus annexes FA-only (D : questions pour le responsable qualité ; E : erreurs de calcul ; F : liste de contrôle du dossier de décision ; G : synthèse pour le directeur de projet). **Parité FR/FA à trancher** (même point que P01 à P07) : FR 30,7 p., FA 21,3 p.
- **F11 P08 décks** : `outils/decks_f11_p08.py` → `sources/Formation-11/F11-Partie-08-deck-{FR,FA}.json` (54 diapositives FR, 53 FA). PPTX `presentations/F11-Partie-08-Cas-Industriel-Diagnostic-Decision-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points [À DOCUMENTER] F11 P08** : HLB d'un silicone polyéther ; plage de pH et de température de stabilité des silicones polyéther ; méthode de taille de gouttelettes ; seuils de pré-dispersion, de séparation et de film collant ; critères d'arrêt et de pilote ; éditions des normes sensorielles et de friction (partie 06) ; fiches fournisseur à demander ; ambition d'allégations selon le produit fini ; CosIng 57121 (fonction à confirmer) ; pagination de Fiume et coll. 2023 et de Griffin 1949 ; dates du règlement (UE) 2024/1328 ; auteurs et année de PMC11187014.
- **Formation 11 (10 h) : parties 01 à 08 terminées.** Décks FR/FA et PPTX présents pour P01 à P08 ; `check_pptx.py` 0 alerte sur les PPTX P01, P06, P07 et P08 (P05 régénéré après correction des diapositives `quote`, 0 alerte).

## Formation 12 — Formulation anti-acné et séborégulation ciblée (11 h, 8 parties)

Ordre : FR de chaque partie, validation, FA, décks et PPTX. Cadre : formulation cosmétique uniquement ; aucun diagnostic, aucun test cutané ; données fictives identifiées.

### F12 P01 — Physiopathologie, vocabulaire et limites cosmétiques

- **F12 P01 FR** (validé) : `sources/Formation-12/F12-Partie-01-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-01-Acne-Seboregulation-FR.docx` : **8 579 mots, 25,1 p.** (cible du plan : 28 p. ; écart accepté à la validation). Sections 1 à 4 (terrain multifactoriel, lésions, allégations, carte de preuves), atelier (section 5), dix erreurs, exercices, auto-évaluation, glossaire, déroulé 80 min, limites, sources, annexes A à E.
- **F12 P01 FA** (validé) : `sources/Formation-12/F12-Partie-01-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-01-Acne-Seboregulation-FA.docx` : **9 774 mots, 21,4 p.** Traduction de l'ensemble du FR, plus **annexes FA-only** (ج à س : glossaire bilingue, unités, exemples d'allégations, cas fictif, FAQ, notes de formateur, fiche de données, termes marketing, questions de groupe, corrigés des exercices 1 à 10). **Parité FR/FA à trancher** (même point que F11).
- **F12 P01 décks** : `outils/decks_f12_p01.py` → `sources/Formation-12/F12-Partie-01-deck-{FR,FA}.json` (32 diapositives chacun). PPTX `presentations/F12-Partie-01-Physiopathologie-Vocabulaire-Limites-Cosmetiques-{FR,FA}.pptx`, `check_pptx.py` 0 alerte.
- **Points [À DOCUMENTER] F12 P01** : pages de Scholz et Kilian (2016, *Int J Syst Evol Microbiol*) ; pagination de Picardo et coll. (2009, *Dermatoendocrinology* 1(2), doi 10.4161/derm.1.2.8472) ; édition de la norme ASTM D523 (D523-14 à confirmer) ; statut réglementaire des actifs cités (section 3.2) selon le marché visé.
- **Reste F12 : P02 à P08** (FR, validation, FA, décks, PPTX).

### F12 P02 — Acide salicylique, Zinc PCA et niacinamide : matières et preuves

- **F12 P02 FR** (validé) : `sources/Formation-12/F12-Partie-02-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-02-Acne-Seboregulation-FR.docx` : **9 851 mots, ≈ 28,8 p.** (cible du plan : 30 p. ; écart accepté à la validation). Sections 1 à 4 (acide salicylique : solubilité, pH, annexe III ; Zinc PCA : identité, teneur en sel et en zinc, compatibilité ; niacinamide : Shalita 1995, Draelos 2006, stabilité ; dossier matière et décision), atelier (section 5 : masse commerciale, audit de grade, cas intégré, grille), dix erreurs, exercices, auto-évaluation, glossaire, déroulé 85 min, limites, sources, annexes A à C. Calculs 1 à 8 (fictifs ; calcul 4 approximatif).
- **F12 P02 FA** (validé, avec annexes FA-only) : `sources/Formation-12/F12-Partie-02-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-02-Acne-Seboregulation-FA.docx` : **9 716 mots, 21,0 p.** Traduction de l'ensemble du FR, plus **annexes FA-only** (ت : table des calculs ; ث : valeurs de référence ; ج : cinq points clés ; چ : guide de l'animateur ; ح : quatre scénarios courts avec corrigés ; خ : questions de révision). **Parité FR/FA à trancher** (même point que P01 à P08) : FR 28,8 p., FA 21,0 p.
- **F12 P02 décks** : `outils/decks_f12_p02.py` → `sources/Formation-12/F12-Partie-02-deck-{FR,FA}.json` (31 diapositives chacun). PPTX `presentations/F12-Partie-02-Matieres-Preuves-Limites-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FR corrigé après un titre de tableau trop long ; FA en RTL).
- **Points [À DOCUMENTER] F12 P02** : mécanisme et données de réduction du sébum du Zinc PCA (source primaire absente, donnée fournisseur non publiée) ; méthode d'observation de la compatibilité Zinc PCA et gélifiant, avec seuils ; références complètes de Shalita et coll. 1995 (liste d'auteurs), Draelos et coll. 2006 (titre), Forbat et coll. 2017 (pagination), SCCS/1675/25 (date) ; version consolidée de l'annexe III et date de l'entrée 98 ; statut réglementaire de la niacinamide dans l'UE non relevé ; CosIng 38970 (lecture à vérifier). Toutes les concentrations et masses de calcul sont fictives.
### F12 P03 — pH, spéciation et solubilité de l'acide salicylique

- **F12 P03 FR** (validé ; corrigé après validation) : `sources/Formation-12/F12-Partie-03-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-03-Acne-Seboregulation-FR.docx` : **8 715 mots, ≈ 25,5 p.** (cible du plan : 28 p. ; écart accepté à la validation). Correction factuelle §1.3 : avec un pKa de 3,20, la fraction non ionisée à pH 3 est **plus élevée** (≈ 61 % contre 48 %), et non plus faible ; la phrase a été corrigée en FR et en FA. Sections 1 à 4 (relation pH/pKa, solubilité et dilution, plan d'essais, interprétation), atelier (section 5), règle de décision, approfondissement (section 6), erreurs, exercices, glossaire, limites, sources, annexes A à D. Calculs 1 à 8 (fictifs ou idéalisés).
- **F12 P03 FA** (validé, avec annexes FA-only) : `sources/Formation-12/F12-Partie-03-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-03-Acne-Seboregulation-FA.docx` : **10 200 mots, 21,3 p.** Traduction du FR, plus **annexes FA-only** (ث : carte de référence pH/pKa ; ج : quiz avec clé ; چ : erreurs de calcul courantes ; ح : conversions d'unités ; خ : trois cas de discussion fictifs ; د : notes de l'animateur ; ذ : ordre de décision ; ر : check-list de rapport ; س : FAQ ; ش : exemple de rapport fictif ; ض : exercices avec clé). **Parité FR/FA à trancher** : FR 25,5 p., FA 21,3 p.
- **F12 P03 décks** : `outils/decks_f12_p03.py` → `sources/Formation-12/F12-Partie-03-deck-{FR,FA}.json` (32 diapositives chacun). PPTX `presentations/F12-Partie-03-pH-Speciation-Solubilite-{FR,FA}.pptx`, `check_pptx.py` 0 alerte.
- **Points à vérifier F12 P03** : statut réglementaire et grades (comme P01 et P02) ; source du pKa (2,97 SCCS 2018 ; 2,98 EVA00150, projet) ; aucune donnée expérimentale réelle.
### F12 P04 — Concevoir un gel : calculs, pH et système gélifiant

- **F12 P04 FR** (validé) : `sources/Formation-12/F12-Partie-04-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-04-Acne-Seboregulation-FR.docx` : **9 433 mots, 27,6 p.** (cible du plan : 30 p. ; écart accepté à la validation, « continue »). Sections 1 à 6 (architecture, bilan de masse, ordre d'ajout, contrôles et stabilité, atelier, approfondissement), dix erreurs, exercices, auto-évaluation, glossaire, déroulé 85 min, limites, sources, annexes A à D. Calculs 1 à 8 fictifs.
- **F12 P04 FA** (validé, avec annexes FA-only) : `sources/Formation-12/F12-Partie-04-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-04-Acne-Seboregulation-FA.docx` : **9 920 mots, 21,1 p.** Traduction de l'ensemble du FR, plus **annexes FA-only** (ث à ض). **Parité FR/FA à trancher** (même point que P01 à P03) : FR 27,6 p., FA 21,1 p. ; les annexes ث à ض ne figurent pas dans le FR (ث : valeurs de référence ; ض : références FA à compléter).
- **F12 P04 décks** : `outils/decks_f12_p04.py` → `sources/Formation-12/F12-Partie-04-deck-{FR,FA}.json` (35 diapositives chacun). PPTX `presentations/F12-Partie-04-Concevoir-un-Gel-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL). Décimales FA conservées avec le point (comme la source FA).
- **Points [À DOCUMENTER] F12 P04** : fiches de grades réelles (§1.3) ; références réglementaires des annexes (§1.7) ; méthode de mesure du pH (§4.2) ; conditions de stabilité (§4.6) ; chapitres de Barel et coll. (2014) ; version consolidée du règlement 1223/2009 et statut du règlement 655/2013 (§13) ; références FA de l'annexe ض. Données de lot, rapport et calculs fictifs : ne pas les réemployer.
- **Décision utilisateur (P04)** : FA validé ; parité FR/FA : annexes ث à ض restent **FA-only** (écart accepté : FR 27,6 p., FA 21,1 p.).

### F12 P05 — Compatibilité du Zinc PCA et de la niacinamide dans le système gélifiant

- **F12 P05 FR** (validé, « continue » ; écart accepté : 22,5 p. contre cible 28 p.) : `sources/Formation-12/F12-Partie-05-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-05-Acne-Seboregulation-FR.docx` : **7 700 mots, 22,5 p.** (cible indicative du plan : 28 p. ; écart à décider). Sections 1 à 6 (préparer l'essai, Zinc PCA et gélifiant anionique, niacinamide et association, protocole et décision, atelier, approfondissement), calculs 1 à 6 fictifs, tableaux 1 à 3, dix erreurs, exercices, auto-évaluation, glossaire, déroulé 80 min, limites, sources, annexes A à D.
- **Cadrage** : trame P05 absente du dépôt ; périmètre tiré du renvoi de la partie 04 (« compatibilité du Zinc PCA et de la niacinamide dans le système gélifiant »), validé par l'utilisateur.
- **Points [À DOCUMENTER] F12 P05** : masse molaire exacte du Zinc PCA (300 g/mol fictif dans les calculs) ; solubilité et pH de précipitation des sels de zinc dans la matrice ; cinétique d'hydrolyse de la niacinamide ; seuils de tolérance des grades de gélifiant ; méthode de séparation du surnageant ; statut réglementaire de la niacinamide selon le marché.
- **F12 P05 FA** (validé par l'utilisateur, « valide et continue » ; parité FA-only conservée) : `sources/Formation-12/F12-Partie-05-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-05-Acne-Seboregulation-FA.docx` : **9 771 mots, 21,0 p.** Traduction complète des sections 1 à 13 et des annexes A à D, plus **annexes FA-only** (ه à ص : سناریوهای کوتاه، پرسش‌های متداول, راهنمای مربی, فهرست بازبینی, الگوی تصمیم, واژه‌نامهٔ دوزبانه, فیش محاسبه‌ها, پرسش‌های باز, سه پروندهٔ بحث, خواندن پروتکل, آزمون چندگزینه‌ای, فهرست گزارش). Ces annexes ne contiennent aucune donnée nouvelle. **Parité FR/FA à trancher** (FR 22,5 p., FA 21,0 p.).
- **F12 P05 décks** : `outils/decks_f12_p05.py` → `sources/Formation-12/F12-Partie-05-deck-{FR,FA}.json` (29 diapositives chacun). PPTX `presentations/F12-Partie-05-Zinc-PCA-Niacinamide-Compatibilite-{FR,FA}.pptx`, `check_pptx.py` 0 alerte (FA en RTL).
- **Points [À DOCUMENTER] F12 P05** : masse molaire exacte du Zinc PCA (300 g/mol fictif dans les calculs) ; solubilité et pH de précipitation des sels de zinc dans la matrice ; cinétique d'hydrolyse de la niacinamide ; seuils de tolérance des grades de gélifiant ; méthode de séparation du surnageant ; statut réglementaire de la niacinamide selon le marché.
- **Reste F12 : P06 à P08** (FR, validation, FA, décks, PPTX). Trame P06 à P08 à fournir par l'utilisateur (absente du dépôt).

### F12 P06 — Conservation et stabilité microbiologique

- **Trame** : fournie par l'utilisateur (« fais-le toi-même ») ; périmètre choisi par l'agent : conservation et stabilité microbiologique, cadre cosmétique, test de défi, sans résultat réel.
- **F12 P06 FR** (**en attente de validation**) : `sources/Formation-12/F12-Partie-06-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-06-Acne-Seboregulation-FR.docx` : **7 211 mots, 21,1 p.** (cible indicative du plan : 30 p. ; **écart important à décider**). Sections 1 à 13 (vulnérabilité, conservateurs et pH, disponibilité, plan d'essai, atelier, approfondissement, erreurs, exercices 1 à 8, auto-évaluation, glossaire, déroulé 85 min, limites, sources), cas intégré, annexes A à E.
- **Calculs fictifs** : fraction non ionisée (pKa 4,50 fictif) ; forme active ; part libre ; solution mère ; recouvrement ; réduction logarithmique ; comptage après dilution ; remontée après contamination.
- **Points [À DOCUMENTER] F12 P06** : éditions ISO 22716, ISO 11930 (souches, temps de prélèvement), famille ISO 17516 ; version de l'annexe V du règlement 1223/2009 et statut des substances ; méthode de mesure de l'activité de l'eau ; méthode de mesure de la fraction libre ; protocole de simulation d'usage pour pompe et pot ; plages de comptage ; calendrier de la norme.
- **Reste F12 : P06 (validation, FA, décks, PPTX) puis P07 et P08.** Trame P07 et P08 à définir.

### F12 P06 FA — en attente de validation

- **F12 P06 FA** (**en attente de validation**) : `sources/Formation-12/F12-Partie-06-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-06-Acne-Seboregulation-FA.docx` : **9 499 mots, 21,1 p.** Traduction des sections 1 à 13, calculs 1 à 8, exercices 1 à 8, annexes A à E (E = ه), cas intégré.
- **Annexes FA-only** (sans donnée nouvelle, parité FR/FA à trancher comme pour P04 et P05) : و (scénarios), ز (questions fréquentes), ح (notes de formateur), ط (liste avant essai), ی (fiche de calculs), ک (lexique), ل (questions ouvertes), م (trois cas de discussion), ن (lecture de protocole), س (quiz), ع (liste de rapport), ف (tableau de mesures), ص (tableau fictif et corrigé), ق (exemples de conclusions), ض (note de langue), ظ (carte de laboratoire), غ (comparaison de deux protocoles), questions de révision finales.
- **Points [À DOCUMENTER] ajoutés** : pKa 4,50 fictif (à remplacer par les données du fournisseur) ; références de la liste « à documenter » du FA reprises du FR.
- **Décks et PPTX P06** : non commencés. Ordre : validation FA, puis décks FR/FA, PPTX, commit.

### F12 P06 — validation FA, décks et PPTX

- **F12 P06 FA validé** par l'utilisateur (« valide et continue ») ; parité FR/FA : annexes FA-only conservées, écart de pagination accepté (même décision que P04 et P05).
- **Décks** : `outils/decks_f12_p06.py` → `sources/Formation-12/F12-Partie-06-deck-{FR,FA}.json` (29 diapositives chacun). Calculs 4 et 5 corrigés pour suivre le texte source (solution mère 0,30 ÷ 0,10 = 3,00 g, véhicule 2,70 g ; recouvrement 0,27 ÷ 0,30 = 90 %).
- **PPTX** : `presentations/F12-Partie-06-Conservation-Stabilite-Microbienne-{FR,FA}.pptx` (29 diapositives chacun), `check_pptx.py` 0 alerte.
- **Reste F12 : P07 et P08** (trame à définir).

### F12 P07 — Stabilité physique et rhéologie

- **Trame définie par l'agent** (aucune trame fournie) : tenue physique d'un gel (séparation, synérèse, viscosité, couleur), rhéologie de base (viscosité, G' et G''), plan de stabilité avec témoin et critères écrits, lecture en trois catégories. Hors périmètre : sensorialité, tolérance, efficacité (renvoi aux parties 02, 06 et 08). P08 : dossier, allégations et revue de conformité.
- **F12 P07 FR** (**en attente de validation**) : `sources/Formation-12/F12-Partie-07-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-07-Acne-Seboregulation-FR.docx` : **7 187 mots, 21,0 p.** (cible du plan : 28 p., écart à décider). Sections 1 à 13, calculs 1 à 8, exercices 1 à 8, cas intégré, annexes A à F.
- **Calculs fictifs** : variation de viscosité −10,0 % ; écart de pH +0,15 ; séparation 4,0 % ; rapport après cycles 81,7 % ; moyenne 12 067 mPa·s et dispersion 4,1 % ; comparaison au témoin −9,6 % ; marge 2,3 ; ΔE 1,5.
- **Points [À DOCUMENTER] F12 P07** : guide de stabilité des produits cosmétiques (référence, édition, date) ; pertinence des conditions de stress issues de la pharmacie ; températures et seuils pour un marché réel ; normes de viscosimétrie et de colorimétrie ; protocole de mesure G' et G'' ; références sur polymères ioniques.

### F12 P07 — validation FR, FA, décks et PPTX

- **F12 P07 FR validé** par l'utilisateur (« continue », tel quel, écart de cible accepté : 21,0 p. pour une cible de 28 p.).
- **F12 P07 FA** (**en attente de validation**) : `sources/Formation-12/F12-Partie-07-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-07-Acne-Seboregulation-FA.docx` : **9 573 mots, 21,0 p.** Traduction des sections 1 à 13, calculs 1 à 8, exercices 1 à 8, cas intégré, annexes A à F (F = و). Annexes FA-only : ز (scénarios), ح (questions fréquentes), ط (liste avant essai), ی (fiche de calculs), ک (lexique), ل (questions ouvertes), م (trois cas), ن (lecture de protocole), س (quiz), ع (liste de rapport), ف (tableau des mesures), ص (tableau fictif et corrigé), ق (comparaison de protocoles), ض (note de langue), ظ (carte de laboratoire), غ (exercice complémentaire), plus cartes de questions, rapport d'une page, lecture d'allégations, calendrier type, note finale. Parité FR/FA : annexes FA-only conservées (même décision que P04 à P06).
- **Décks** : `outils/decks_f12_p07.py` → `sources/Formation-12/F12-Partie-07-deck-{FR,FA}.json` (34 diapositives chacun).
- **PPTX** : `presentations/F12-Partie-07-Stabilite-Physique-Rheologie-{FR,FA}.pptx` (34 diapositives chacun), `check_pptx.py` 0 alerte.
- **Points [À DOCUMENTER] F12 P07 (FA)** : référence du guide de stabilité cosmétique ; pertinence des conditions de pharmacie ; températures et seuils pour un marché réel ; normes de viscosimétrie et colorimétrie ; protocole G′/G″ ; références polymères ioniques ; documents réglementaires et calendrier.
- **Reste F12 : P08** (trame à définir : dossier, allégations et revue de conformité).

- **F12 P07 FA validé** par l'utilisateur (« valide et continue »). Parité : annexes FA-only conservées. **F12 P07 terminée.** Passage à F12 P08.

### F12 P08 — Dossier, allégations et revue de conformité

- **Trame définie par l'agent** (aucune trame fournie) : contenu et responsabilités du dossier d'information produit ; échelle de force des allégations ; mots à risque et frontière cosmétique–médicament ; matrice allégation–preuve ; grille de revue en huit blocs ; étiquetage (ordre des ingrédients, durée après ouverture) ; atelier sur une fiche fictive. Hors périmètre : avis juridique, méthodes d'évaluation de sécurité, protocoles sur personnes, classement d'un produit à la limite.
- **F12 P08 FR** (**en attente de validation**) : `sources/Formation-12/F12-Partie-08-Acne-Seboregulation-FR.md`, DOCX `enrichi-21p/Formation-12/FR/F12-Partie-08-Acne-Seboregulation-FR.docx` : **7 249 mots, 21,2 p.** (cible du plan : 30 p. ; écart à décider). Sections 1 à 13, calculs 1 à 8, exercices 1 à 8, cas intégré, annexes A à F, fin de la formation.
- **Calculs fictifs** : couverture 60 % ; teneur 1,42 % (écart −0,08 point) ; intervalle 1,54–1,70 % ; marge 0,4 point (20 %) ; ordre des ingrédients ; date limite ; taux 95 % ; fréquence de revue.
- **Points [À DOCUMENTER] F12 P08** : numéros d'articles et versions consolidées du 1223/2009 ; version du 655/2013 et texte exact ; référence INCI et CAS ; règle exacte de l'ordre des ingrédients ; méthode d'évaluation de sécurité ; exigences éthiques et de consentement ; définitions cosmétique/médicament ; cadre hors Union.

- **F12 P08 FR validé** par l'utilisateur (« valide et continue ») ; cible 30 p., écart accepté (21,2 p.). Passage au FA P08.

- **F12 P08 FA** (**en attente de validation**) : `sources/Formation-12/F12-Partie-08-Acne-Seboregulation-FA.md`, DOCX `enrichi-21p/Formation-12/FA/F12-Partie-08-Acne-Seboregulation-FA.docx` : **9 542 mots, 21,2 p.** Sections 1 à 13, cas intégré, annexes A à F, annexes A à F, annexes FA-only (آ, ب, پ, ت, ث, ذ, ج-۲, چ-۲, puis ز à غ déjà présentes), note finale. Décks et PPTX non produits.
- **Parité FR/FA** (point non tranché, à signaler) : le FA P08 comporte des annexes FA-only (environ 2 300 mots de plus que le FR : 9 542 contre 7 249 mots).

- **F12 P08 FA validé** par l'utilisateur (« valide et continue ») ; 9 542 mots, 21,2 p. Parité FR/FA (annexes FA-only, environ 2 300 mots de plus que le FR) : non tranchée, à signaler. Passage aux décks P08.
- **F12 P08 décks et PPTX** : `outils/decks_f12_p08.py` ; décks `sources/Formation-12/F12-Partie-08-deck-FR.json` et `-FA.json` (35 diapositives chacun) ; PPTX `presentations/F12-Partie-08-Dossier-Allegations-Conformite-FR.pptx` et `-FA.pptx`. Contrôle de débordement : 0 alerte. Atelier des décks aligné sur la section 5 du texte validé (gel zinc PCA / niacinamide).
- **Lot F11–F12 validé** par l'utilisateur (ton et densité) ; F12 terminée (P01 à P08). Parité FR/FA : l'utilisateur a choisi « aligner le FA sur le FR » (retrait des annexes FA-only) ; contrainte des 21 p. minimum à confirmer avant toute modification. F13 non commencée.
- **Parité FR/FA** : décision de l'utilisateur « garder les annexes FA-only (statu quo) ». Aucune modification des fichiers F11 et F12. FA reste au-dessus de 21 p.
- **F13 P01 FR** (en attente de validation, **écart de pagination à signaler**) : `sources/Formation-13/F13-Partie-01-Retinoides-Bakuchiol-Anti-Age-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-01-Retinoides-Bakuchiol-Anti-Age-FR.docx` : **5 639 mots, 16,5 p.** (cible du plan : 29 p. pour 1 h 25 ; écart à décider). Sections 1 à 15 (familles, mécanismes, bakuchiol, comparaison Dhaliwal 2019, cadre SCCS, calculs 1 à 5 fictifs, atelier, approfondissement, erreurs, exercices, auto-évaluation, glossaire, déroulé 85 min, limites, sources), annexe A.
- **Points [À DOCUMENTER] F13 P01** : pagination de Dhaliwal et coll. 2019 (BJD 180(2):289-296) ; Chaudhuri & Bojanowski 2014 ; SCCS/1576/16 et SCCS/1639/21 (versions finales, dates) ; texte consolidé Annexe III (vitamine A, 0,3 % et 0,05 % RE) ; facteurs de conversion par forme ; texte et seuil de la mention d'avertissement ; références de biologie des rétinoïdes ; stabilité du bakuchiol.
- **F13 P01 FR validé** par l'utilisateur (« valide et continue ») ; 5 639 mots, 16,5 p. (écart à la cible de 29 p. accepté). Passage au FA P01.
- **F13 P01 FA** (en attente de validation, **écart de pagination à signaler**) : `sources/Formation-13/F13-Partie-01-Retinoides-Bakuchiol-Anti-Age-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-01-Retinoides-Bakuchiol-Anti-Age-FA.docx` : **5 749 mots, 13,1 p.** (FR 16,5 p. ; cible 29 p. ; minimum 21 p. pour 1 h, non atteint). Traduction complète des sections 1 à 15, annexe A, plus annexes FA-only ب (fiche de lecture d'une étude), پ (FAQ), ت (scénarios), ث (exercice de lecture de promesses), ج (QCM), چ (questions de groupe), ح (note de langue). Aucune donnée nouvelle. Décks et PPTX non produits.
- **F13 P01 FA validé** par l'utilisateur (13,1 p., écart accepté). Passage aux décks P01.
- **F13 P01 décks et PPTX** : `outils/decks_f13_p01.py` ; décks `sources/Formation-13/F13-Partie-01-deck-FR.json` et `-FA.json` (39 diapositives chacun) ; PPTX `presentations/F13-Partie-01-Retinoides-Bakuchiol-Anti-Age-FR.pptx` et `-FA.pptx`. Contrôle de débordement : 0 alerte (citation de la diapositive 22 raccourcie pour tenir). **F13 P01 terminée (FR, FA, décks, PPTX).** Prochaine étape : F13 P02.
- **F13 P01 validée** par l'utilisateur (« valider et continuer ») : FR 16,5 p., FA 13,1 p. (écart accepté), décks et PPTX FR/FA. Passage à F13 P02.
- **F13 P02 FR** (en attente de validation, **écart de pagination à signaler**) : `sources/Formation-13/F13-Partie-02-Stabiliser-Retinoide-Formule-Emballage-Controle-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-02-Stabiliser-Retinoide-Formule-Emballage-Controle-FR.docx` : **5 849 mots, 17,1 p.** (cible 29 p. ; écart à décider). Sections 1 à 15 (facteurs de dégradation, stratégies, plan de suivi, calculs 1 à 6 fictifs, cas intégré « crème en flacon transparent », atelier sur fiche de stabilité, approfondissement, erreurs, exercices, auto-évaluation, glossaire, déroulé 85 min, limites, sources), annexe A.
- **Points [À DOCUMENTER] F13 P02** : spécifications de teneur de référence (90–110 % utilisée comme exemple de travail) ; protocoles de photostabilité ; antioxydants autorisés et teneurs ; données comparatives rétinol–rétinal ; protocole de durée après ouverture ; références de chimie et de formulation des rétinoïdes. Les sources commerciales consultées n'ont pas été retenues comme preuves.
- **F13 P02 FR étoffé** : ajout des sections 8.6 (trois formules fictives comparées), 8.7 (lecture prudente d'une étude accélérée), 8.8 (résultat hors spécification), annexes B (gabarit de conclusion de stabilité) et C (tableau de suivi fictif). **7 244 mots, 21,2 p.** (seuil 21 p. atteint ; cible du plan 29 p. toujours ouverte). En attente de validation avant le FA.
- **F13 P02 FA** (en attente de validation) : source `sources/Formation-13/F13-Partie-02-Stabiliser-Retinoide-Formule-Emballage-Controle-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-02-Stabiliser-Retinoide-Formule-Emballage-Controle-FA.docx` : **9 787 mots, 21,3 p.** (seuil 21 p. atteint). Parité FR : sections 1 à 15 et annexes A à C traduites ; annexes FA-only ت à ط (statu quo) : fiche d'évaluation, FAQ, scénarios, exercices à choix multiple, annexe-guide de nomenclature, gabarits de rapport et de revue, exercices complémentaires, tableau de référence des données fictives. Données fictives identiques au FR, toutes marquées ساختگی ; points [باید مستند شود] conservés.
- **F13 P02 FA validé** (« valider », 21,3 p., 9 787 mots) ; annexes FA-only ت à ط conservées (statu quo).
- **F13 P02 décks et PPTX** : `_pilotage/outils/decks_f13_p02.py` ; `_pilotage/sources/Formation-13/F13-Partie-02-deck-FR.json` et `-FA.json` (41 diapositives chacun) ; `presentations/F13-Partie-02-Stabiliser-Retinoide-Formule-Emballage-Controle-FR.pptx` et `-FA.pptx` ; `check_pptx.py` : 0 alerte (FR et FA).
- **F13 P02 validée** (« valider et continue ») : FR 21,2 p. ; FA 21,3 p. ; décks et PPTX FR et FA livrés (41 diapositives chacun, 0 alerte). Passage à F13 P03.
- **Réécriture F13 selon le catalogue officiel** (`présentation/Formation-13-…/FR/` sur `main`) : décision de l'utilisateur de réécrire P01 et P02 selon les sections du catalogue, puis de continuer avec P03. Les versions validées antérieures sont archivées dans `_pilotage/sources/Formation-13/archive-plan-v1/` (P01 : familles et mécanismes ; P02 : stabilité), sans suppression.
- **F13 P01 (catalogue « Vieillissement cutané et objectifs cosmétiques ») FR : brouillon** : sections 1 à 4 du catalogue (avec plages horaires) et atelier modulable, puis approfondissement (5 à 8), erreurs, exercices, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à D. Source `sources/Formation-13/F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-FR.docx` : **7 203 mots, 21,1 p.** En attente de validation.
- **F13 P02 (catalogue « Famille des rétinoïdes : noms et différences ») FR : brouillon** : sections 1 à 4 du catalogue (avec plages horaires), atelier modulable, approfondissement (5 à 8), erreurs, exercices, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à D. Source `sources/Formation-13/F13-Partie-02-Famille-Retinoides-Noms-Differences-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-02-Famille-Retinoides-Noms-Differences-FR.docx` : **7 212 mots, 21,1 p.** En attente de validation. Points à vérifier : DOI Dhaliwal 2019, références SCCS, statut réglementaire, sources [À DOCUMENTER].
- **F13 P01 FA (catalogue) : rédigé, DOCX construit** : source `sources/Formation-13/F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-FA.docx` : **54 747 caractères, 21,1 p.** (base RTL 2 600 caractères/page). Validé en FR par l'utilisateur. Non relu par un locuteur. Les sections 1 à 4 et les annexes ont été rédigées en persan sur la base de la structure FR ; les sections 5 à 8 et 9 à 15 sont traduites de la version FR validée. Annexes ajoutées en FA seulement (F à U) : exemples de briefs, grille de méthodes, lecture de protocoles, lexique anglais–persan, exercices supplémentaires. **Décks FR/FA et PPTX de P01 : non produits.**
- **F13 P01 (catalogue) : décks et PPTX produits** : `_pilotage/outils/decks_f13_p01_catalogue.py` (génère FR et FA, 18 diapositives chacun) ; décks `_pilotage/sources/Formation-13/F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-deck-FR.json` et `-FA.json` ; PPTX `presentations/F13-Partie-01-Vieillissement-Objectifs-Cosmetiques-FR.pptx` et `-FA.pptx`. Contrôle géométrique : 0 alerte. Les anciens décks F13 P01 (plan v1) restent en place et sont à retirer après validation. **P01 terminée (FR, FA, décks, PPTX). Reste : P02 FA, décks, PPTX, puis P03.**
- **F13 P02 (catalogue « Famille des rétinoïdes : noms et différences ») FA : DOCX construit** : source `sources/Formation-13/F13-Partie-02-Famille-Retinoides-Noms-Differences-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-02-Famille-Retinoides-Noms-Differences-FA.docx` : **53 920 + ajouts = 55 013 caractères, 21,2 p.** Non relu par un locuteur. Sections 1 à 4, 5 à 8 et 9 à 15 rédigées en persan à partir de la version FR validée ; annexes N à V ajoutées en FA seulement. Décks FR/FA (`_pilotage/outils/decks_f13_p02_catalogue.py`, 18 diapositives chacun) et PPTX `presentations/F13-Partie-02-Famille-Retinoides-Noms-Differences-FR.pptx` / `-FA.pptx` : 0 alerte. **P02 terminée (FR validé, FA, décks, PPTX). Reste : P03.**
- **F13 P03 (catalogue « Lire les preuves et situer le bakuchiol ») FR : brouillon** : sections 1 à 4 du catalogue (avec plages horaires), atelier modulable (mini-lecture critique d'un résumé), approfondissement (5 à 8 : taille d'effet, témoin, analyses, durée, produit commercial, transfert de preuve, degré de confiance, pièges), calculs fictifs, cas intégré, erreurs, exercices, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à D. Source `sources/Formation-13/F13-Partie-03-Lire-Preuves-Situer-Bakuchiol-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-03-Lire-Preuves-Situer-Bakuchiol-FR.docx` : **7 216 mots, 21,1 p.** En attente de validation. Points à vérifier : référence et DOI de l'étude bakuchiol–rétinol (aucun chiffre de cette étude n'est repris), références CONSORT, recommandations d'allégations.
- **F13 P03 (catalogue « Lire les preuves et situer le bakuchiol ») FA : brouillon, en attente de validation** : source `sources/Formation-13/F13-Partie-03-Lire-Preuves-Situer-Bakuchiol-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-03-Lire-Preuves-Situer-Bakuchiol-FA.docx` : **54 780 caractères, 21,1 p.** (base RTL 2 600 caractères/page). Sections 1 à 15, atelier modulable et annexes A à D traduits du FR validé. Annexes FA-only E à T (lexique, tableau de correspondance, scénarios, liste de contrôle, exercices de réécriture, QCM, modèle de rapport, FAQ client, etc.) : sans équivalent FR, sans donnée nouvelle, à signaler ou à aligner sur le FR. Texte non relu par un locuteur ; décks et PPTX non produits.
- **F13 P03 FA validée** par l'utilisateur (« valide continue ») : 54 780 caractères, 21,1 p. ; annexes FA-only E à T conservées (statu quo, sans équivalent FR).
- **F13 P03 décks et PPTX** : `outils/decks_f13_p03_catalogue.py` ; décks `sources/Formation-13/F13-Partie-03-Lire-Preuves-Situer-Bakuchiol-deck-FR.json` et `-FA.json` (20 diapositives chacun) ; PPTX `presentations/F13-Partie-03-Lire-Preuves-Situer-Bakuchiol-FR.pptx` et `-FA.pptx` ; `check_pptx.py` : 0 alerte (FR et FA). **F13 P03 terminée (FR, FA, décks, PPTX).** Prochaine étape : F13 P04 (catalogue « Dossiers matières : bakuchiol, HPR, ubiquinone » à vérifier sur `origin/main`).
- **F13 P04 (catalogue « Dossier matière : Bakuchiol, HPR et Ubiquinone ») FR : brouillon, en attente de validation** : source `sources/Formation-13/F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-FR.docx` : **7 201 mots, 21,1 p.** Sections 1 à 4 du catalogue (identité du lot, prémélange, fiche de compatibilité, portes de décision, avec plages horaires), atelier modulable (audit d'un dossier simulé), approfondissement (5 à 8, dont calculs fictifs et cas intégré), erreurs, exercices, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à F. Le catalogue `main` ne contient que 783 mots pour cette partie : les sections 5 à 15 et les annexes sont développées ici en méthode, sans donnée chimique, de stabilité ou de tolérance nouvelle. Points [À DOCUMENTER] : méthodes, spécifications, stabilité, réglementation. Décks et PPTX non produits.
- **F13 P04 FA : brouillon, en attente de validation** (FR en attente de validation, à valider d'abord) : source `sources/Formation-13/F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-FA.docx` : **54 684 caractères, 21,0 p.** Traduction des sections 1 à 15, de l'atelier et des annexes A à F du FR, avec développements FA-only (annexes G à V : lexique, tableau de correspondance des preuves, scénarios, QCM, grille de réponse fournisseur, exercices de certificat, calculs supplémentaires). Annexes FA-only sans équivalent FR, sans donnée réelle. Texte non relu par un locuteur. Décks et PPTX non produits.
- **F13 P04 (catalogue « Dossier matière : Bakuchiol, HPR et Ubiquinone ») validée** (FR et FA, « valider ») : FR 7 201 mots, 21,1 p. ; FA 54 685 caractères, 21,0 p. Annexes FA-only G à V conservées (statu quo, sans équivalent FR). Décks `outils/decks_f13_p04_catalogue.py` → `sources/Formation-13/F13-Partie-04-…-deck-FR.json` et `-FA.json` (20 diapositives chacun) ; PPTX `presentations/F13-Partie-04-Dossier-Matiere-Bakuchiol-HPR-Ubiquinone-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte (FR et FA). **F13 P04 terminée.** Prochaine étape : F13 P05.
- **F13 P05 (catalogue « Stabilité et plan de compatibilité ») FR** : source `sources/Formation-13/F13-Partie-05-Stabilite-Plan-Compatibilite-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-05-Stabilite-Plan-Compatibilite-FR.docx` : **7 189 mots, 21,0 p.** Sections 1 à 4 du catalogue (avec plages horaires 05:36–07:00), atelier modulable hors des 84 min, approfondissement (5 et 8, dont 8.1 à 8.16), calculs fictifs 6.1 à 6.6, cas intégré, erreurs, exercices 1 à 13, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à N. Validé par l'utilisateur (« valider »).
- **F13 P05 FA** : source `sources/Formation-13/F13-Partie-05-Stabilite-Plan-Compatibilite-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-05-Stabilite-Plan-Compatibilite-FA.docx` : **54 621 caractères, 21,0 p.** Traduction des sections 1 à 15, de l'atelier et des annexes A à N du FR, avec annexes FA-only O à AP marquées « (افزوده) » (corrigé des exercices, exemple de rapport fictif, cartes de scénarios, vocabulaire à éviter, arbre de décision, prérequis, réécriture de phrases). Données fictives marquées comme telles ; texte non relu par un locuteur natif. Validé par l'utilisateur (« valider le FA et commiter »).
- **F13 P05 décks et PPTX** : `outils/decks_f13_p05_catalogue.py` ; décks `sources/Formation-13/F13-Partie-05-Stabilite-Plan-Compatibilite-deck-{FR,FA}.json` (42 diapositives chacun) ; PPTX `presentations/F13-Partie-05-Stabilite-Plan-Compatibilite-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte (FR et FA). **F13 P05 terminée.** Prochaine étape : F13 P06.
- **F13 P06 (catalogue « Architecture de formule et calculs ») FR** : source `sources/Formation-13/F13-Partie-06-Architecture-Formule-Calculs-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-06-Architecture-Formule-Calculs-FR.docx` : **7 191 mots, 21,0 p.** Sections 1 à 4 du catalogue (avec plages horaires 07:00–08:24), atelier modulable hors des 84 min, approfondissement (5 à 8), calculs fictifs 6.1 à 6.7, cas intégré, erreurs, exercices, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à P. Validé par l'utilisateur (« valider »).
- **F13 P06 FA** : source `sources/Formation-13/F13-Partie-06-Architecture-Formule-Calculs-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-06-Architecture-Formule-Calculs-FA.docx` : **54 603 caractères (build_docx : 9 735 mots, 21,0 p.)**. Traduction des sections 1 à 15, de l'atelier et des annexes A à P du FR, avec annexes FA-only Q à AN marquées « (افزوده) » (conversions, trois bilans à lots différents, scénarios, QCM, exemple à deux puis trois ingrédients, FAQ formateurs, modèles). Données fictives marquées ; textes non relus par un locuteur natif. Points « باید مستند شود / باید بررسی شود » conservés (à traiter comme [À DOCUMENTER]/[À VÉRIFIER]). En attente de validation.
- **F13 P06 décks et PPTX** : `outils/decks_f13_p06_catalogue.py` ; décks `sources/Formation-13/F13-Partie-06-Architecture-Formule-Calculs-deck-{FR,FA}.json` (23 diapositives chacun) ; PPTX `presentations/F13-Partie-06-Architecture-Formule-Calculs-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte (FR et FA). En attente de validation du FA avant commit.
- **F13 P07 (catalogue « Procédé de fabrication et maîtrise des risques ») FR** : source `sources/Formation-13/F13-Partie-07-Procede-Fabrication-Maitrise-Risques-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-07-Procede-Fabrication-Maitrise-Risques-FR.docx` : **7 179 mots, 21,0 p.** Sections 1 à 4 du catalogue (08:24–09:48), revue de risque, atelier modulable hors des 84 min, approfondissement (5.1 à 5.10, 8.1 à 8.24), calculs fictifs 6.1 à 6.5, cas intégré, erreurs, exercices, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à P. Validé par l'utilisateur (« valider »). Aucune recette commerciale ; valeurs de procédé marquées [À DOCUMENTER].
- **F13 P07 FA** : source `sources/Formation-13/F13-Partie-07-Procede-Fabrication-Maitrise-Risques-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-07-Procede-Fabrication-Maitrise-Risques-FA.docx` : **54 596 caractères (build_docx : 9 444 mots, 21,0 p.)**. Traduction des sections 1 à 15, de l'atelier et des annexes A à P du FR, avec annexes FA-only Q à AQ marquées « (افزوده) » (checklist, fiche de station, vocabulaire anglais–persan, scénarios, QCM, cartes de révision, exercices, analyse de tiers). Marqueurs « باید مستند شود / باید بررسی شود » conservés. Texte non relu par un locuteur natif. En attente de validation.
- **F13 P07 décks et PPTX** : `outils/decks_f13_p07_catalogue.py` ; décks `sources/Formation-13/F13-Partie-07-Procede-Fabrication-Maitrise-Risques-deck-{FR,FA}.json` (21 diapositives chacun) ; PPTX `presentations/F13-Partie-07-Procede-Fabrication-Maitrise-Risques-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte (FR et FA). En attente de validation du FA avant commit.
- **F13 P08 (catalogue « Contrôles qualité et stratégie de stabilité ») FR** : source `sources/Formation-13/F13-Partie-08-Controles-Qualite-Strategie-Stabilite-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-08-Controles-Qualite-Strategie-Stabilite-FR.docx` : **7 199 mots, 21,0 p.** FR validé.
- **F13 P08 FA** : source `sources/Formation-13/F13-Partie-08-Controles-Qualite-Strategie-Stabilite-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-08-Controles-Qualite-Strategie-Stabilite-FA.docx` : **54 619 caractères (build_docx : 9 331 mots, 21,0 p.)**. Traduction des sections intro à 15 et des annexes A à R, complétée par des développements et annexes propres au FA (5.11–5.12, 8.29–8.38, annexes S à AI), marqués « ویژهٔ نسخهٔ فارسی ». En attente de validation.
- **F13 P08 décks et PPTX** : `outils/decks_f13_p08_catalogue.py` ; décks `sources/Formation-13/F13-Partie-08-Controles-Qualite-Strategie-Stabilite-deck-{FR,FA}.json` (21 diapositives chacun) ; PPTX `presentations/F13-Partie-08-Controles-Qualite-Strategie-Stabilite-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte. En attente de validation avant commit.
- **F13 P09 (catalogue « Dépannage, déviations et BPL ») FR** : source `sources/Formation-13/F13-Partie-09-Depannage-Deviations-BPL-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-09-Depannage-Deviations-BPL-FR.docx` : **7 920 mots, 21,9 p.** En attente de validation.
- **F13 P09 FA** : source `sources/Formation-13/F13-Partie-09-Depannage-Deviations-BPL-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-09-Depannage-Deviations-BPL-FA.docx` : **55 027 caractères (build_docx : 9 352 mots, 21,2 p.)**. Traduction des sections intro à 15 et des annexes A à R, complétée par 5.11–5.14, 8.29–8.36 et annexes S à AI propres au FA (marquées « ویژهٔ نسخهٔ فارسی »). En attente de validation.
- **F13 P09 décks et PPTX** : `outils/decks_f13_p09_catalogue.py` ; décks `sources/Formation-13/F13-Partie-09-Depannage-Deviations-BPL-deck-{FR,FA}.json` (24 diapositives chacun) ; PPTX `presentations/F13-Partie-09-Depannage-Deviations-BPL-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte. En attente de validation avant commit.
- **F13 P10 (catalogue « Étude de cas et évaluation d'une formule industrielle ») FR** : source `sources/Formation-13/F13-Partie-10-Etude-Cas-Evaluation-Formule-FR.md`, DOCX `enrichi-21p/Formation-13/FR/F13-Partie-10-Etude-Cas-Evaluation-Formule-FR.docx` : **7 285 mots, 21,3 p.** Sections 1 à 4 du catalogue (avec plages 12:36–14:00), atelier modulable hors des 84 min, section 5 (5.1 à 5.10), calculs fictifs 6.1 à 6.6, cas E-FICT-10 (section 7), approfondissement (8.1 à 8.28), erreurs, exercices 1 à 10, auto-évaluation, glossaire, déroulé 84 min, limites, sources, annexes A à H (fr-f : I à R). En attente de validation.
- **F13 P10 FA** : source `sources/Formation-13/F13-Partie-10-Etude-Cas-Evaluation-Formule-FA.md`, DOCX `enrichi-21p/Formation-13/FA/F13-Partie-10-Etude-Cas-Evaluation-Formule-FA.docx` : **54 308 caractères (build_docx : 9 310 mots, 21,1 p.)**. Traduction des sections 1 à 15 et des annexes du FR, complétée par des annexes propres au FA (AA à AW). Données fictives marquées ; texte non relu par un locuteur natif. En attente de validation.
- **F13 P10 décks et PPTX** : `outils/decks_f13_p10_catalogue.py` ; décks `sources/Formation-13/F13-Partie-10-Etude-Cas-Evaluation-Formule-deck-{FR,FA}.json` (24 diapositives chacun) ; PPTX `presentations/F13-Partie-10-Etude-Cas-Evaluation-Formule-{FR,FA}.pptx` ; `check_pptx.py` : 0 alerte (FR et FA). En attente de validation avant commit.
- **Écart à signaler** : les titres de sections indiquent 12:36–14:00 (84 min), mais le déroulé pédagogique compte des blocs de 5 à 20 min ; même incohérence qu'en P08 et P09.
