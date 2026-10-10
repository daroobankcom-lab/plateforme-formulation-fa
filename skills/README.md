# Skills UI/UX installés dans ce dépôt

Ce dossier contient des **skills** (guides de conception pour agents IA) destinés à améliorer
l'interface des sites. Ils sont chargés automatiquement grâce aux instructions du fichier
`AGENTS.md` à la racine du dépôt.

➡️ **Guide d'utilisation complet (en français) : [`docs/GUIDE-SKILLS-ARENA.md`](../docs/GUIDE-SKILLS-ARENA.md)**

## Contenu installé

| Dossier | Origine (GitHub) | Rôle |
|---|---|---|
| `pro-max-ui-ux-pro-max/` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ⭐ Skill principal : intelligence de design (styles, palettes, polices, UX, icônes, stacks). Moteur de recherche local : `scripts/search.py` |
| `pro-max-design-system/` | idem | Architecture de tokens de design (primitifs → sémantiques → composants) |
| `pro-max-brand/` | idem | Cohérence de marque (identité, voix, contrôles) |
| `pro-max-design/` | idem | Logos, bannières, images sociales, CIP |
| `pro-max-banner-design/` | idem | Bannières web / réseaux sociaux |
| `pro-max-slides/` | idem | Présentations HTML |
| `pro-max-ui-styling/` | idem | Patterns shadcn/ui + Tailwind (polices canvas non incluses) |
| `emil-kowalski-animate/` | [delphi-ai/animate-skill](https://github.com/delphi-ai/animate-skill) | Animations Next.js/React d'après le cours « Animations on the Web » d'Emil Kowalski (easing, durées, patterns, perf, a11y) |
| `jakub-krehel/` | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | Suite `better-*` : revue croisée accessibilité / layout / texte / typo / couleurs / polish |

## Skills `better-*` de Jakub Krehel

| Skill | Usage |
|---|---|
| `better-interface` | 🎯 Revue complète croisant tous les `better-*` — **point d'entrée recommandé pour un audit** |
| `better-ui` | Polish : rayons, ombres, icônes, états, micro-animations |
| `better-typography` | Échelle typo, interlignage, coupures, ponctuation |
| `better-colors` | Palettes, tokens sémantiques, contraste (OKLCH) |
| `better-accessibility` | Clavier, focus, ARIA, formulaires, WCAG 2.2 |
| `better-layout` | Groupement, alignement, ordre de lecture, responsive/RTL |
| `better-writing` | Micro-textes : libellés, erreurs, états vides |
| `interface-review` | Revue d'une branche / PR / diff non commité |
| `explain-interface` | Explique comment un site/effet est construit (URL ou capture) |
| `break` | Stress-teste un composant dans tous ses états |
| `build-design` | Construit l'UI depuis un fichier Figma ou une image |
| `state-machine` | Affiche tous les états d'un composant sur une page jetable |
| `variant` | Génère plusieurs variantes d'un composant pour choisir |

## Licences

Tous les skills sont sous licence **MIT** — voir `LICENSE-ui-ux-pro-max` et `jakub-krehel/_meta/LICENSE`.
Le dossier `jakub-krehel/_meta/` contient le README original et la doc de l'auteur.

## Mise à jour

```bash
# Exemple : mettre à jour la suite Jakub Krehel
curl -sL https://codeload.github.com/jakubkrehel/skills/tar.gz/refs/heads/main | tar xz --strip-components=1 -C skills/jakub-krehel
```
