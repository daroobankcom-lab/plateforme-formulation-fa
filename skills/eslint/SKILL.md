---
name: eslint
description: ESLint linting for JavaScript and TypeScript with flat config (eslint.config.js/mjs) — setup, rules, React/Next.js plugins and CI checks for this repository. Use when adding or fixing lint rules, configuring linting, or reviewing code quality issues. Source — github.com/eslint/eslint (MIT).
---

# ESLint — analyse statique du code

**Source :** [eslint/eslint](https://github.com/eslint/eslint) — licence MIT — « Find and fix problems in your JavaScript code. »
Documentation : https://eslint.org/docs/latest/

## 1. Principe

ESLint détecte les **problèmes** du code (variables inutilisées, hooks React mal utilisés, erreurs
probables, failles simples) et peut corriger certains d'entre eux (`--fix`). Il ne gère pas le style
d'écriture : c'est Prettier (voir le skill `prettier`).

## 2. Configuration — « flat config »

Le format moderne est `eslint.config.js` (ou `.mjs`). Exemple minimal pour ce projet TypeScript :

```js
// eslint.config.mjs
import { defineConfig } from "eslint/config";
import js from "@eslint/js";
import tseslint from "typescript-eslint";
import reactHooks from "eslint-plugin-react-hooks";

export default defineConfig([
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files: ["**/*.{ts,tsx}"],
    plugins: { "react-hooks": reactHooks },
    rules: {
      "react-hooks/rules-of-hooks": "error",
      "react-hooks/exhaustive-deps": "warn",
    },
  },
  { ignores: [".next/**", "node_modules/**", "skills/**", "next-env.d.ts"] },
]);
```

Installation :

```bash
npm install --save-dev eslint @eslint/js typescript-eslint eslint-plugin-react-hooks
npx eslint .                 # analyser le projet
npx eslint --fix .           # corriger automatiquement ce qui peut l'être
```

> Pour générer une configuration de départ : `npm init @eslint/config@latest`.

## 3. Règles prioritaires pour ce site

| Règle | Pourquoi ici |
|---|---|
| `react-hooks/rules-of-hooks` | Erreurs de hooks dans les Client Components |
| `react-hooks/exhaustive-deps` | Effets dépendants de données (catalogue, panier) |
| `@typescript-eslint/no-unused-vars` | Code mort dans `lib/` et `app/` |
| `no-eval`, `no-implied-eval` | Sécurité : aucune exécution de code dynamique |
| `react/no-danger` (plugin `eslint-plugin-react`) | Alerte sur `dangerouslySetInnerHTML` (risque XSS) |

Pour Next.js, le plugin officiel `eslint-config-next` apporte des règles spécifiques (images, liens,
polices) ; vérifier sa compatibilité avec la version de Next du projet avant de l'ajouter.

## 4. Intégration

- Ajouter un script `"lint": "eslint ."` dans `package.json` (absent actuellement).
- Lancer `npm run lint` avant chaque PR, en CI à côté de `npx tsc --noEmit` et `npm run build`.
- Ne pas désactiver une règle globalement pour faire passer un fichier : utiliser
  `// eslint-disable-next-line <règle> -- raison` ligne par ligne.

## 5. Ordre de travail

1. `npx eslint .` → lister les erreurs (ne rien corriger à l'aveugle).
2. Corriger les **erreurs** de sécurité et de hooks en priorité, puis les warnings.
3. Relancer `npx tsc --noEmit` et `npm run build` après les corrections.
