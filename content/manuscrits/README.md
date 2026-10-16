# Manuscrits — livres en persan (brouillons)

Ce dossier contient la rédaction, en persan (fa, RTL), des livres destinés à la partie
persanophone du site. **Rien ici n'est visible sur le site tant qu'un livre n'est pas
explicitement publié.**

## Documents de pilotage éditorial (lire avant d'écrire)

| Fichier | Rôle |
|---|---|
| `PROMPT-MAITRE-LIVRES.md` | Brief éditorial réutilisable de la collection (structure, pagination, illustrations, déontologie, méthode, checklist, paramètres `{{...}}`) |
| `CARTE-DUPLICATION-CONTENUS.md` | Inventaire des contenus existants (livres, chapitres du guide général, 113 blogs, cours) + zones blanches + candidats de prochains livres |
| `PLAN-50-LIVRES.md` | Feuille de route des 50 sujets de la collection |

> **Emplacement des livres en production.** Le dossier `content/manuscrits/` est prévu pour le
> travail de rédaction isolé. En pratique, les livres déjà rédigés vivent dans
> `content/livres/<slug>/` (`meta.json`, `00-plan.md`, `NOTES.md`, `chapitres/`, `images/`,
> `exports/`), parce que c'est cette arborescence qu'attend `scripts/build-livre.py` pour produire
> `livre.html`. **Convention retenue pour la collection : `content/livres/<slug>/`.**

## Structure

```
content/manuscrits/
├── README.md
└── <slug-du-livre>/              ← un dossier par livre (ex. zarfiat-emulsion)
    ├── meta.json                 ← titre, auteur, description, statut
    ├── 00-avant-propos.md        ← chapitres dans l'ordre (préfixe numérique)
    ├── 01-introduction.md
    └── 02-….md
```

## meta.json (modèle)

```json
{
  "slug": "nom-du-livre",
  "titre": "عنوان کتاب",
  "auteur": "گروه آموزشی کاسمتیک‌پرو",
  "description": "خلاصه‌ای کوتاه برای فهرست کتاب‌ها.",
  "langue": "fa",
  "statut": "brouillon",
  "chapitres": ["00-avant-propos.md", "01-introduction.md"]
}
```

`statut` : `brouillon` (par défaut) → `relecture` → `publie`.

## Règles de rédaction

- Un fichier Markdown par chapitre ; titre du chapitre en `#`, sections en `##` et `###`.
- Texte en persan, ponctuation persane (`،` `؛` `؟`), chiffres à conserver tels quels.
- Noms chimiques et INCI en latin, entre parenthèses au besoin.
- Pas d'images ni de fichiers lourds ici : les illustrations iront dans `public/` après validation.
- Chaque chapitre terminé fait l'objet d'un commit (`Manuscrit <slug> : chapitre NN`).

## Publication

La publication (page de lecture, prix, téléchargement) n'est pas automatique. Elle demande
une validation explicite et la correction préalable de l'achat sans paiement (voir l'audit du site).
