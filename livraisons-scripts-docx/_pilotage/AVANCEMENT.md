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

## 5. Reste à faire

- Formation 01 : parties 03 à 08 (6 parties).
- Formations 02 à 31 : 208 parties.
- Traduction persane des parties enrichies (les 216 fichiers FA sont à parité).
- Présentation unique par formation (assemblage automatique des decks de parties).

## 6. Règle de sourçage appliquée

Chaque valeur quantitative est soit référencée (DOI, PMID, norme ISO, texte réglementaire),
soit explicitement marquée comme exemple pédagogique. Aucune dose, aucun seuil et aucune
allégation clinique n'est avancé sans référence vérifiable.
