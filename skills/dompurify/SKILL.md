---
name: dompurify
description: DOMPurify HTML/MathML/SVG sanitizer to prevent XSS when rendering untrusted or third-party HTML (article bodies, comments, rich text, imported content). Use when inserting HTML from any non-trusted source into the DOM or building HTML for an external CMS. Source — github.com/cure53/DOMPurify (MPL-2.0 OR Apache-2.0).
---

# DOMPurify — nettoyage HTML contre les XSS

**Source :** [cure53/DOMPurify](https://github.com/cure53/DOMPurify) — licence **MPL-2.0 OR Apache-2.0** (double licence).
« A DOM-only, super-fast, uber-tolerant XSS sanitizer for HTML, MathML and SVG. »

## 1. Quand l'utiliser

Règle : **toute chaîne HTML qui ne vient pas de votre code de confiance doit être nettoyée** avant
d'arriver dans le DOM (`innerHTML`, `dangerouslySetInnerHTML`, `document.write`…).

Dans ce dépôt :
- Le blog et les pages (`app/blog/[slug]/page.tsx`, `data/articles.json`) sont rendus via des
  blocs React (`h2`, `p`, `ul`, `quote`) → **pas de HTML brut**, donc DOMPurify n'est pas requis.
  Ne pas introduire `dangerouslySetInnerHTML` sans le nettoyer avec DOMPurify.
- Le module de distribution (`lib/distribution.ts`) **construit** du HTML pour WordPress et HubSpot
  (`htmlDepuisTexte`) à partir de texte, en l'échappant avec `echapperHtml`. Si un jour ce HTML
  inclut du contenu généré par IA ou importé d'une source externe, le passer par DOMPurify avant envoi.
- Un futur système de commentaires ou de contenu enrichi (saisie utilisateur) **doit** utiliser DOMPurify.

## 2. Utilisation

```bash
npm install dompurify
```

```ts
import DOMPurify from "dompurify";

// Configuration sûre par défaut
const propre = DOMPurify.sanitize(htmlNonFiable);

// Restreindre à du HTML de contenu (aucun script, aucun style inline)
const propreContenu = DOMPurify.sanitize(htmlNonFiable, {
  USE_PROFILES: { html: true },
  FORBID_TAGS: ["style", "script", "iframe"],
  FORBID_ATTR: ["style", "onerror", "onload"],
});

// Rendu React (Client Component uniquement)
<div dangerouslySetInnerHTML={{ __html: propreContenu }} />
```

### Côté serveur (Next.js, Route Handler, Server Component)

DOMPurify a besoin d'un DOM. Sur Node.js, utiliser une fenêtre fournie par `jsdom` ou le paquet
`isomorphic-dompurify`. Ne jamais désactiver la purification « parce que c'est côté serveur ».

## 3. Options utiles

| Option | Effet |
|---|---|
| `USE_PROFILES: { html: true }` | Autorise uniquement HTML (pas SVG/MathML) |
| `ALLOWED_TAGS` / `ALLOWED_ATTR` | Liste blanche explicite |
| `FORBID_TAGS` / `FORBID_ATTR` | Interdictions ciblées |
| `RETURN_DOM_FRAGMENT: true` | Retourne un fragment DOM au lieu d'une chaîne |
| `ADD_ATTR: ["target"]` | Ajoute un attribut (ex. `target="_blank"` avec `rel="noopener"`) |

Hooks : `DOMPurify.addHook("afterSanitizeAttributes", …)` pour forcer `rel="noopener noreferrer"` sur les liens.

## 4. Règles

- Nettoyer **au moment de l'affichage** (ou de l'envoi), et garder la valeur brute en base/JSON.
- Ne jamais écrire sa propre expression régulière de nettoyage HTML.
- Compléter avec une **CSP** (voir le skill `helmet`) : DOMPurify réduit le risque, la CSP limite l'impact.
- Ajouter un test avec un payload connu (`<img src=x onerror=alert(1)>`) avant de livrer.
