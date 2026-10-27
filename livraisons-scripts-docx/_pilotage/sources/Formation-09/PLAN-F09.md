# Formation 09 — Mousses galéniques et systèmes moussants : plan d'enrichissement

Standard : `_pilotage/STANDARD-PAGES.md`. Durée 1 h = 21 pages = 7 200 mots (342 mots/page), Georgia 11 pt, interligne 1,5, Letter.
Une partie 2 h = 42 pages. Chaque partie enrichie contient les neuf rubriques du standard (rappel, corps, 2 tableaux, 1 calcul posé, 1 cas résolu, pièges, auto-évaluation, glossaire, bibliographie vérifiée).

| Partie | Titre | Durée | Cible | Brouillon actuel (mots) | Fichier cible |
|---|---|---|---|---|---|
| 01 | Mousse, interfaces, foisonnabilité, nettoyage | 1 h | 21 p. / 7 200 mots | 1 544 | F09-Partie-01-Mousse-Interfaces-Foamabilite-Nettoyage-FR.docx |
| 02 | Lire les matières : SCAA, glucoside, aloe | 1 h | 21 p. / 7 200 mots | 1 229 | F09-Partie-02-Lire-Matieres-SCAA-Glucoside-Aloe-FR.docx |
| 03 | Concevoir trois bases moussantes | 1 h | 21 p. / 7 200 mots | 1 180 | F09-Partie-03-Concevoir-Trois-Bases-Moussantes-FR.docx |
| 04 | Fabrication, pH, viscosité | 1 h | 21 p. / 7 200 mots | 1 204 | F09-Partie-04-Fabrication-pH-Viscosite-FR.docx |
| 05 | Mesurer la mousse, tester la pompe | 1 h | 21 p. / 7 200 mots | 1 128 | F09-Partie-05-Mesurer-Mousse-Tester-Pompe-FR.docx |
| 06 | Douceur, rinçage, sensoriel | 1 h | 21 p. / 7 200 mots | 1 139 | F09-Partie-06-Douceur-Rincage-Sensoriel-FR.docx |
| 07 | Travaux pratiques BPL, comparaison | 1 h | 21 p. / 7 200 mots | 1 182 | F09-Partie-07-Travaux-Pratiques-BPL-Comparaison-FR.docx |
| 08 | Cas industriel : diagnostic et évaluation | 1 h | 21 p. / 7 200 mots | 1 172 | F09-Partie-08-Cas-Industriel-Diagnostic-Evaluation-FR.docx |

Total cible : 168 pages FR (≈ 57 600 mots), plus les versions FA, les decks et les PPTX.

## Ordre de travail (par partie, sans validation intermédiaire demandée)

1. Plan détaillé de la partie (sections, tableaux, calcul, cas, pièges, glossaire, sources à vérifier).
2. Rédaction FR en mesurant en caractères et en mots (`build_docx.py`, mode FR).
3. Sourçage : chaque chiffre suivi de sa source ou de « exemple pédagogique » ; références vérifiées par DOI, PubMed ou norme ; `[À DOCUMENTER : …]` en cas de doute.
4. DOCX FR dans `enrichi-21p/Formation-09/FR/`, commit et push.
5. Traduction FA complète (pas de résumé), mesure, DOCX FA dans `enrichi-21p/Formation-09/FA/`.
6. Deck JSON FR et FA (`decks_f09_p0X.py`, `decks_f09_p0X_fa.py`), PPTX dans `presentations/`, `check_pptx.py` sans alerte.
7. Mise à jour `_pilotage/AVANCEMENT.md`, commit, push.

## État à la date de rédaction

- F08 : terminée (FR et FA : DOCX, decks, PPTX). Dernier commit F08 : `427134c`.
- F09 : aucune partie enrichie. Les brouillons de 1 100 à 1 550 mots sont à étendre à 7 200 mots chacun.
- Première cible : F09 partie 01 (FR).
