---
name: prettier
description: Prettier opinionated code formatter — configuration, editor/CI integration and rules for formatting JS, TS, JSX, JSON, CSS, Markdown and YAML in this repository. Use when formatting code, setting up a formatting check, or resolving style diffs. Source — github.com/prettier/prettier (MIT).
---

# Prettier — formatage du code

**Source :** [prettier/prettier](https://github.com/prettier/prettier) — licence MIT — « Opinionated Code Formatter ».
Documentation : https://prettier.io/docs/

## 1. Principe

Prettier analyse le code, puis le réécrit selon **ses propres règles**, en tenant compte de la
longueur maximale de ligne. Le but : ne plus débattre du style en revue de code. Il ne corrige pas la
logique ; c'est le rôle d'ESLint (voir le skill `eslint`).

Langages couverts : JavaScript, TypeScript, JSX, JSON, CSS/SCSS/Less, HTML, Markdown, YAML, GraphQL.

## 2. Utilisation dans ce dépôt

Le dépôt **n'a pas encore** de configuration Prettier. Installation recommandée (en dépendance de développement) :

```bash
npm install --save-dev prettier
npx prettier --check .          # vérifier sans modifier
npx prettier --write <fichier>  # formater un fichier précis
```

Ne pas formater massivement `skills/`, `package-lock.json` ni `data/` (JSON métier) sans vérification :
ajouter un `.prettierignore` si nécessaire.

## 3. Configuration suggérée (`.prettierrc.json`)

Adapter aux conventions déjà présentes dans le code (guillemets doubles, point-virgule) :

```json
{
  "semi": true,
  "singleQuote": false,
  "trailingComma": "all",
  "printWidth": 100,
  "tabWidth": 2
}
```

> ⚠️ Avant d'appliquer `--write` sur tout le dépôt, faire un commit isolé « format only » pour
> que la revue reste lisible. Vérifier que les textes **persans** (RTL) ne sont pas altérés.

## 4. Intégration

- **Éditeur** : activer « format on save » avec l'extension Prettier.
- **Avant commit** : hook pre-commit (ex. `lint-staged`) limité aux fichiers modifiés.
- **CI** : `npx prettier --check .` doit échouer si un fichier n'est pas formaté.

## 5. Règles à retenir

- Le formatage est **non négociable** : ne pas ajouter d'exceptions ad hoc dans le code ; utiliser
  `// prettier-ignore` uniquement pour un bloc précis (ex. tableau aligné manuellement).
- Ne pas combiner Prettier avec des règles ESLint de style (`indent`, `quotes`…) : les laisser à Prettier.
- Les fins de ligne doivent rester **LF** (voir `.gitattributes` : `*.sh text eol=lf`).
