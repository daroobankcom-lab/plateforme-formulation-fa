# Plan d'expansion — 9 livres, format « édition scientifique »

Cible : 300–400 pages, 10–15 chapitres, 20–30 p./chapitre, **243 mots/page** (mesuré sur PDF réel).

| # | slug | mots | pages ≈ | manque (mots) | manque (p.) |
|---|---|---|---|---|---|
| 1 | atr-odkolon-fa | 19,401 | 80 | 65,649 | 270 |
| 2 | kerm-powder-pooshesh-fa | 9,109 | 37 | 75,941 | 313 |
| 3 | krem-dor-cheshm-fa | 7,416 | 31 | 77,634 | 319 |
| 4 | zed-cherook-peptide-fa | 15,436 | 64 | 69,614 | 286 |
| 5 | formulation-cosmetique-fa | 24,367 | 100 | 60,683 | 250 |
| 6 | zad-aftab-spf-fa | 36,084 | 148 | 48,966 | 202 |
| 7 | saboon-sard-sonati-fa | 31,141 | 128 | 53,909 | 222 |
| 8 | krem-shab-fa | 78,064 | 321 | 6,986 | 29 |
| 9 | krem-giahi-khaneghi-fa | 19,138 | 79 | 65,912 | 271 |

**Total manquant : 525,294 mots ≈ 2,162 pages.**

## Chaîne validée (testée de bout en bout dans ce dépôt)

```
# 1. couverture d'un livre (ou de tous)
python3 scripts/couverture/famille.py <slug>
python3 scripts/couverture/famille.py --only-written

# 2. ajout de sections rédigées à un chapitre
python3 scripts/remplir-chapitre.py <chap.md> <sections.json>

# 3. PDF complet : couverture + page de titre + sommaire paginé + corps + signets
python3 scripts/construire-livre-pdf.py <slug>
```

Un environnement Python avec PyMuPDF, Pillow et fontTools est nécessaire
(`pip install pymupdf pillow fonttools brotli`).

## Règles de rédaction

- Une section = 2 à 6 paragraphes + 1 tableau + un closer (نکته / قاعده / تمرین).
- Chiffres persans ; pas de chaînes d'opérateurs symboliques (× ÷ −).
- Chaque affirmation chiffrée est située (conditions, méthode, limite).
- Dernier paragraphe du livre = `**خط سرخ …`.

## État au 4 décembre 2026

| livre | avant | après | pages |
|---|---|---|---|
| atr-odkolon-fa | 3 400 mots | **19 401 mots** | 56 → 81 |
| kerm-powder-pooshesh-fa, krem-dor-cheshm-fa | — | non repris dans cette passe | — |

Les couvertures des neuf livres existent sous `content/livres/<slug>/images/couverture/`.
Seul `krem-giahi-khaneghi-fa` a été régénéré (les huit autres étaient déjà conformes).
