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
| `taste-skill/` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Skill principal `design-taste-frontend` (v2 expérimental) : direction esthétique pour pages vitrines et refontes, avec garde-fous anti-générique |
| `design-motion-principles/` | [kylezantos/design-motion-principles](https://github.com/kylezantos/design-motion-principles) | Créer ou auditer les animations ; workflows et références intégrés (Emil, Jakub, Jhey) |

> Le lien « Jakub Krehel Skills » vers `kylezantos/design-motion-principles` désigne un
> skill **inspiré** de ses principes, publié par Kyle Zantos. Les skills officiels de Jakub
> sont déjà installés dans `jakub-krehel/`.
>
> UI/UX Pro Max était déjà installé lors de cet ajout : son `SKILL.md`, ses données et
> ses scripts correspondent au dépôt amont vérifié à
> `50d8a7de0900119855614541f15a1a616691eb33` (pas de réinstallation nécessaire).
> Taste Skill a été copié depuis `717446e07a78d4e6d7918b1fde1a263378eebac9`
> (skill principal uniquement) et Design Motion Principles depuis
> `4a9ca879f24a361f4dca4174fe2da0f67b5ddee3` (skill complet). Ces copies ne sont
> pas des sous-modules Git ni des dépendances npm ; elles ne modifient pas le site seules.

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

Tous les skills sont sous licence **MIT** — voir `LICENSE-ui-ux-pro-max`,
`LICENSE-taste-skill`, `LICENSE-design-motion-principles` et
`jakub-krehel/_meta/LICENSE`. Le dossier `jakub-krehel/_meta/` contient le
README original et la doc de l'auteur.

## Mise à jour

Pour actualiser Taste ou Design Motion, consulter d'abord les changements et la licence
sur les dépôts amont, puis remplacer **uniquement** `skills/taste-skill/` depuis
`Leonxlnx/taste-skill/skills/taste-skill/` ou `skills/design-motion-principles/` depuis
`kylezantos/design-motion-principles/skills/design-motion-principles/`. Copier aussi la
licence correspondante et mettre à jour les révisions ci-dessus. Pour UI/UX Pro Max,
conserver l'installation actuelle et vérifier les écarts avant toute mise à jour.
Ne jamais copier les dossiers `.git`, les assets de démonstration ou les outils du dépôt
amont dans la racine du site.
