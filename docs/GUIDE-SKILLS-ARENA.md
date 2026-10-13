# 🎨✍️ Guide — Utiliser les skills IA (UI/UX, Blog, SEO, Marketing & Science) avec l'agent Arena

Ce guide explique comment **utiliser les skills installés** (UI/UX Pro Max, Emil Kowalski,
Jakub Krehel, design-motion-principles, taste-skill) avec l'agent Arena pour améliorer vos
sites, en persan d'abord, puis en français.
Ce guide explique comment **utiliser les 6 packs de skills installés** dans le dossier `skills/`
avec l'agent Arena pour améliorer vos interfaces et **rédiger des articles de blog scientifiques,
optimisés SEO et orientés conversion** sur votre plateforme en persan (`plateforme-formulation-fa`)
et en français (`plateforme-formulation`).
Ce guide explique comment **utiliser les skills installés** (UI/UX Pro Max, Taste Skill,
Design Motion Principles, Emil Kowalski et Jakub Krehel) avec l'agent Arena pour améliorer
vos sites, en persan d'abord, puis en français.

---

## 1. Ce qui est installé dans `skills/`

Cinq packs de skills, copiés dans le dossier **`skills/`** du dépôt (licence MIT, sources GitHub) :

| Pack | Dossier | Ce qu'il apporte |
|---|---|---|
| **UI/UX Pro Max** (134k ⭐) | `skills/pro-max-*` | Intelligence de design : choix de styles, palettes, polices, guidelines UX, patterns par stack (dont Next.js). Contient un **moteur de recherche** en Python. |
| **Emil Kowalski — Animations** | `skills/emil-kowalski-animate/` | Les règles d'animation du cours « Animations on the Web » : easing, durées, patterns React/Next.js prêts à l'emploi, performance et accessibilité. |
| **Jakub Krehel — better-*** (7,6k ⭐) | `skills/jakub-krehel/` | 14 skills d'audit et de polish : accessibilité WCAG 2.2, layout, typographie, couleurs, micro-textes, revue d'interface complète. |
| **design-motion-principles** (1,2k ⭐) | `skills/design-motion-principles/` | Motion design en 2 modes : **create** (composants animés avec une intention claire) et **audit** (rapport HTML des animations « slop »). D'après Emil Kowalski, Jakub Krehel, Jhey Tompkins. |
| **taste-skill** (94k ⭐) | `skills/taste-skill/` | 13 skills **anti-slop** : interdit le design générique « généré par IA ». Briefs, direction artistique, landing pages, portfolios, redesigns, image → code, génération d'images. |
Six packs de skills open-source (licence MIT, sources GitHub) sont intégrés au dépôt :

### A. Packs Rédaction de Blog, SEO, Marketing & Science
| Pack | Dossier | Source GitHub | Ce qu'il apporte |
|---|---|---|---|
| **Marketing Skills** (54,3k ⭐) | `skills/marketing-skills/` | `coreyhaines31/marketingskills` | **50 skills** : stratégie de contenu (`content-strategy`), copywriting (`copywriting`), relecture en 7 passes (`copy-editing`), SEO IA (`ai-seo`), réseaux sociaux (`social`), emails (`emails`), conversion (`cro`, `offers`, `lead-magnets`). |
| **Scientific Agent Skills** (48,5k ⭐) | `skills/scientific-skills/` | `K-Dense-AI/scientific-agent-skills` | **177 skills scientifiques** : rédaction scientifique sans invention (`scientific-writing`), esprit critique physico-chimique (`scientific-critical-thinking`), contrôle qualité & BPL (`analytical-method-validation`), normes ISO (`iso-standards-readiness`), plans d'expériences (`experimental-design`), chimie (`medchem`, `rdkit`, `datamol`). |
| **Claude SEO** (18,7k ⭐) | `skills/claude-seo/` | `AgriciDaniel/claude-seo` | **26 skills SEO + 19 agents + scripts Python** : qualité de contenu E-E-A-T (`seo-content`), briefs d'articles (`seo-content-brief`), clusters thématiques (`seo-cluster`), visibilité moteurs IA (`seo-geo`), données structurées JSON-LD (`seo-schema`), SEO multilingue FR↔FA (`seo-hreflang`). |

### B. Packs UI/UX & Design
| Pack | Dossier | Source GitHub | Ce qu'il apporte |
|---|---|---|---|
| **UI/UX Pro Max** (134k ⭐) | `skills/pro-max-*` | `nextlevelbuilder/ui-ux-pro-max-skill` | Intelligence de design : styles, palettes, polices, guidelines UX, patterns Next.js + moteur de recherche local Python. |
| **Emil Kowalski — Animations** | `skills/emil-kowalski-animate/` | `delphi-ai/animate-skill` | Règles d'animation du cours « Animations on the Web » : easing, durées, patterns React/Next.js, performance et accessibilité. |
| **Jakub Krehel — better-*** (7,6k ⭐) | `skills/jakub-krehel/` | `jakubkrehel/skills` | 14 skills d'audit et de polish : accessibilité WCAG 2.2, layout, typographie, couleurs, micro-textes, revue d'interface complète. |

---
Cinq packs de skills sont disponibles dans **`skills/`** du dépôt (licence MIT, sources
GitHub ; voir [`skills/README.md`](../skills/README.md) pour les révisions amont) :

| Pack | Dossier | Ce qu'il apporte |
|---|---|---|
| **UI/UX Pro Max** | `skills/pro-max-*` | Intelligence de design : styles, palettes, polices, guidelines UX, patterns Next.js et **moteur de recherche** Python. Déjà installé avant cette demande. |
| **Taste Skill** | `skills/taste-skill/` | Skill principal `design-taste-frontend` v2 (expérimental) pour cadrer la direction esthétique d'une page vitrine ou d'une refonte. |
| **Design Motion Principles** | `skills/design-motion-principles/` | Modes *Create* et *Audit*, recettes et contrôles pour des animations utiles et accessibles. Dépôt de **Kyle Zantos**, inspiré notamment du travail de Jakub Krehel, sans affiliation officielle. |
| **Emil Kowalski — Animations** | `skills/emil-kowalski-animate/` | Règles d'animation du cours « Animations on the Web » : easing, durées, patterns React/Next.js, performance et accessibilité. |
| **Jakub Krehel — better-*** | `skills/jakub-krehel/` | Skills d'audit et de polish : accessibilité WCAG 2.2, layout, typographie, couleurs, micro-textes, revue d'interface complète. |

## 2. Comment ça marche avec Arena

Arena Agent Mode travaille directement dans votre dépôt GitHub cloné :

```
┌─────────────┐     lit automatiquement      ┌───────────────────────────┐
│ Agent Arena │ ───────────────────────────▶ │ AGENTS.md (racine du dépôt) │
└─────────────┘                              └─────────────┬─────────────┘
                                                           │ oriente vers
                                                           ▼
                                             ┌───────────────────────────┐
                                             │ skills/ (SKILL.md + scripts)│
                                             └───────────────────────────┘
```

1. **`AGENTS.md`** (racine) est lu par l'agent au début de chaque session : il lui indique
   quels skills consulter pour l'UI/UX comme pour la rédaction d'articles de blog, le SEO
   et la rigueur scientifique.
2. **`skills/`** contient les guides `SKILL.md`, les références et les scripts Python locaux.
3. Aucun service externe n'est requis : tout est versionné localement dans le dépôt.

---

## 3. Prompts prêts à l'emploi pour rédiger vos articles de blog

Voici comment combiner vos 3 nouveaux packs (`marketing-skills` + `scientific-skills` + `claude-seo`)
pour enrichir `data/articles.json` :

### 📅 1. Planifier la stratégie éditoriale et les clusters par pôle
```
Utilise les skills content-strategy (marketing-skills) et seo-cluster (claude-seo)
pour me proposer un plan de 12 articles de blog en persan couvrant nos 6 pôles de cours
et nos 3 livres PDF, avec pour chaque article le cours cible vers lequel renvoyer.
```

### ✍️ 2. Rédiger un nouvel article scientifique complet dans `data/articles.json`
```
En utilisant scientific-writing, seo-content et copywriting, rédige un nouvel article
de blog en persan dans data/articles.json sur la formulation avec les acides AHA/BHA/PHA
(contrôle du pH, acide libre, tolérance cutanée) relié à notre cours hydroxy-acides-aha-bha-pha.
```
```
Rédige 3 nouveaux articles de blog en persan dans data/articles.json pour couvrir :
1) La saponification à froid (SAF) et le calcul du surgraissage (Pôle 5)
2) Les tensioactifs doux sans sulfates dans les shampoings liquides (Pôle 4)
3) La barrière cutanée et le ratio céramides / cholestérol / acides gras (Pôle 1)
Respecte les règles de scientific-writing, seo-content (E-E-A-T) et copy-editing.
```

### 🔍 3. Auditer le SEO, l'E-E-A-T et le Schema.org du blog
```
Audite les articles actuels de data/articles.json et les pages app/blog/ avec
seo-content et seo-schema (claude-seo), puis ajoute le balisage JSON-LD BlogPosting
sur app/blog/[slug]/page.tsx.
```
```
Optimise nos articles pour la recherche IA (ChatGPT, Perplexity, Google AI Overviews)
en utilisant les skills seo-geo (claude-seo) et ai-seo (marketing-skills).
```

---

## 4. Prompts prêts à l'emploi pour l'UI/UX

### 🔍 Audit d'interface
```
Fais un audit UI/UX complet de la page d'accueil avec le skill better-interface,
puis corrige les problèmes critiques trouvés.
```

### 🎨 Améliorations ciblées & animations
```
Améliore la typographie du blog avec better-typography (échelle, interlignage, lecture RTL).
```
```
Ajoute des animations subtiles sur les cartes et boutons avec le skill animate
d'Emil Kowalski : hover lift, press feedback, et respecte prefers-reduced-motion.
```

### 🎞️ Motion design (design-motion-principles)
```
Utilise design-motion-principles en mode audit pour passer en revue toutes les animations
du site et produis le rapport HTML.
```
```
Avec design-motion-principles en mode create, construis le composant Carte de cours :
entrée ease-out, sortie ease-in, et explique l'intention de chaque mouvement.
```

### 🛡️ Anti-slop / direction artistique (taste-skill)
```
Utilise taste-skill pour créer la page de vente de la formation : d'abord la direction
artistique, puis le code. Le site est en persan, RTL, esthétique naturel/laboratoire.
```
```
Passe le site existant dans redesign-skill : audit complet, puis corrige les défauts de
design trouvés sans casser l'identité pine/brass.
```

### 🧠 Décisions de design (UI/UX Pro Max)
```
Avec ui-ux-pro-max, propose une direction visuelle pour une page de vente
de formation cosmétique premium (stack Next.js).
```
```
Cherche dans ui-ux-pro-max les meilleures pratiques de layout pour les pages
e-commerce de livres numériques.
```
---

## 5. Scripts Python locaux disponibles
### 🎭 Direction esthétique (Taste Skill)
```
Utilise skills/taste-skill/SKILL.md pour proposer une direction visuelle de la page
d'accueil, en conservant la palette, Vazirmatn et le contenu persan RTL existants.
Ne modifie pas le code avant mon accord.
```

### 🎬 Animations (Design Motion Principles)
```
Utilise skills/design-motion-principles/SKILL.md en mode Audit pour examiner les
transitions du catalogue ; livre un rapport sans modifier le site.
```

### 🧪 Expérimentation
```
Utilise le skill variant pour me faire 3 variantes du bouton Acheter.
```
```
Avec state-machine, montre-moi tous les états du composant CourseCatalog
(chargement, vide, erreur, plein).
```

Depuis la racine du dépôt, vous (ou l'agent) pouvez exécuter les outils locaux inclus :

```bash
# 1. Moteur de recherche UI/UX Pro Max
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "cosmetic education premium natural" --design-system

# 2. Analyse de qualité éditoriale et nettoyage des tournures IA (Claude SEO)
python3 skills/claude-seo/scripts/content_quality.py --help
python3 skills/claude-seo/scripts/content_humanize.py --help
python3 skills/claude-seo/scripts/schema_generate.py --help
```
## 5. Maintenance

- **Mettre à jour un skill** : voir la commande dans `skills/README.md`.
- **Ajouter un skill** : créez `skills/mon-skill/SKILL.md` (frontmatter `name` +
  `description`, puis le guide en Markdown) et référencez-le dans `AGENTS.md`.
- **Taille** : le dossier `skills/` fait ~6 Mo / 305 fichiers — négligeable pour Git.
  Les polices canvas (5,8 Mo) de `ui-styling` ont été volontairement exclues (utiles
  seulement pour générer des maquettes image, pas pour le code web) ; idem pour les
  captures et bandeaux de `taste-skill` (~6 Mo d'assets marketing sans utilité ici).
- **Taille** : le dossier `skills/` fait environ 6 Mo ; les nouveaux skills ajoutent
  seulement du Markdown et des modèles HTML. Les polices canvas de `ui-styling` ont été
  volontairement exclues (utiles seulement pour générer des maquettes image).

## 6. Limite connue

Les skills sont des **guides de connaissance**, pas des logiciels : ils orientent les
choix et les revues de l'agent. Ils n'installent rien, ne touchent pas à votre code seuls,
et ne remplacent pas vos tests. Toujours vérifier le rendu (Docker : `docker compose up`,
ou `npm run dev`) après une modification.
