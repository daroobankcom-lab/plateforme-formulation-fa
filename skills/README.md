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

## Skills motion & anti-slop

### `design-motion-principles/` (kylezantos)
Point d'entrée : `SKILL.md` → détecte le mode (`workflows/create.md` ou `workflows/audit.md`).
Références : `motion-cookbook.md`, `emil-kowalski.md`, `jakub-krehel.md`, `jhey-tompkins.md`,
`anti-checklist.md`, `audit-checklist.md`, `performance.md`, `accessibility.md`.

### `taste-skill/` (Leonxlnx) — index rapide dans `taste-skill/llms.txt`

Le registre de chemins, adapté à ce dépôt, est `taste-skill/skill.sh` :
`bash skills/taste-skill/skill.sh taste-skill` affiche le chemin du `SKILL.md` à lire.

| Skill | Usage |
|---|---|
| `taste-skill/` | ⭐ Skill principal (`design-taste-frontend`) : anti-slop, landing pages, portfolios, redesigns |
| `redesign-skill/` | Auditer et corriger un projet existant avant de le refaire |
| `image-to-code-skill/` | Générer une référence visuelle, l'analyser, puis implémenter le code correspondant |
| `soft-skill/` | UI « luxe discret » : polices premium, espace, profondeur, animations douces |
| `minimalist-skill/` | Interfaces éditoriales épurées (Notion/Linear), palette monochrome stricte |
| `brutalist-skill/` | Interfaces brutes, typo suisse, contraste d'échelle extrême (bêta) |
| `stitch-skill/` | Règles sémantiques compatibles Google Stitch |
| `gpt-tasteskill/` | Génération UI premium « niveau Awwwards » + motion GSAP |
| `output-skill/` | Empêche l'IA de livrer du code incomplet ou des placeholders |
| `taste-skill-v1/` | Version v1 d'origine, pour les projets dépendant de son comportement exact |
| `brandkit/`, `imagegen-frontend-web/`, `imagegen-frontend-mobile/` | Skills **génération d'images uniquement** (pas de code) — non utilisés par ce projet web |

## Licences

Tous les skills sont sous licence **MIT** — voir `LICENSE-ui-ux-pro-max` et le dossier
`_meta/LICENSE` de chaque pack. Les dossiers `_meta/` contiennent le README, la licence, le
CHANGELOG et les manifestes originaux de chaque projet amont.

## Mise à jour

Copier le contenu **par-dessus** le dossier existant (`tar` écrase, les fichiers
disparus en amont restent en place — les supprimer à la main si nécessaire).
Commandes vérifiées depuis la racine du dépôt :

```bash
# Jakub Krehel — les 13 skills better-* vont à la racine du pack
curl -sL https://codeload.github.com/jakubkrehel/skills/tar.gz/refs/heads/main \
  | tar xz --strip-components=2 -C skills/jakub-krehel --wildcards '*/skills'

# Jakub Krehel — licence / README / AGENTS amont dans _meta/
curl -sL https://codeload.github.com/jakubkrehel/skills/tar.gz/refs/heads/main \
  | tar xz --strip-components=1 -C skills/jakub-krehel/_meta \
      --wildcards '*/LICENSE' '*/README.md' '*/AGENTS.md'

# design-motion-principles — SKILL.md + references/ + workflows/
curl -sL https://codeload.github.com/kylezantos/design-motion-principles/tar.gz/refs/heads/main \
  | tar xz --strip-components=3 -C skills/design-motion-principles \
      'design-motion-principles-main/skills/design-motion-principles'

# taste-skill — le dossier skills/ amont est copié tel quel (14 entrées)
curl -sL https://codeload.github.com/Leonxlnx/taste-skill/tar.gz/refs/heads/main \
  | tar xz --strip-components=2 -C skills/taste-skill 'taste-skill-main/skills'
```

> `ui-ux-pro-max` : le moteur de recherche est identique à l'upstream (`src/ui-ux-pro-max`
> en amont). Le dossier `templates/` amont sert au build du dépôt lui-même et n'est pas
> nécessaire au skill.
