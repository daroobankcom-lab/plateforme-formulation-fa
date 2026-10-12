# Skills IA installés dans ce dépôt (UI/UX, Blog, SEO, Marketing & Science)

Ce dossier contient des **skills** (guides de conception, de rédaction éditoriale, de SEO,
de marketing et de rigueur scientifique pour agents IA) destinés à améliorer l'interface
et à rédiger des articles de blog de niveau professionnel sur vos sites (persan & français).
Ils sont chargés automatiquement grâce aux instructions du fichier `AGENTS.md` à la racine du dépôt.

➡️ **Guide d'utilisation complet (en français) : [`docs/GUIDE-SKILLS-ARENA.md`](../docs/GUIDE-SKILLS-ARENA.md)**

---

## 1. Packs Blog, SEO, Marketing & Science (nouveaux)

| Dossier | Origine (GitHub) | Rôle |
|---|---|---|
| **`claude-seo/`** | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (18,7k ⭐) | 🔍 **Suite SEO & GEO complète (26 skills + 19 agents + scripts Python)** : qualité de contenu E-E-A-T (`seo-content`), briefs éditoriaux (`seo-content-brief`), clusters thématiques (`seo-cluster`), JSON-LD Schema.org (`seo-schema`), visibilité moteurs IA (`seo-geo`), multilingue FR↔FA (`seo-hreflang`), e-commerce (`seo-ecommerce`). |
| **`marketing-skills/`** | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (54,3k ⭐) | 📈 **50 skills de Stratégie de Contenu, Copywriting & Croissance** : stratégie de blog (`content-strategy`), rédaction persuasive (`copywriting`), édition en 7 passes (`copy-editing`), SEO IA (`ai-seo`), SEO programmatique (`programmatic-seo`), réseaux sociaux (`social`), newsletters (`emails`), conversion (`cro`, `offers`, `lead-magnets`). |
| **`scientific-skills/`** | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) (48,5k ⭐) | 🧪 **177 skills de Rigueur Scientifique, Chimie & Laboratoire** : écriture scientifique sans hallucination (`scientific-writing`), esprit critique physico-chimique (`scientific-critical-thinking`), validation analytique & BPL (`analytical-method-validation`), normes ISO (`iso-standards-readiness`), plans d'expériences (`experimental-design`), revue de littérature (`literature-review`), chimie (`medchem`, `rdkit`, `datamol`). |

### Principaux skills pour rédiger vos articles de blog

| Domaine | Chemin du skill | Usage principal |
|---|---|---|
| **Stratégie de blog** | `skills/marketing-skills/content-strategy/SKILL.md` | Choisir les sujets par pôle de cours, passer la règle d'*Information-Gain*, bâtir le calendrier éditorial |
| **Brief SEO d'article** | `skills/claude-seo/seo-content-brief/SKILL.md` | Structurer l'intention de recherche, les H2/H3, les questions FAQ et le maillage interne avant d'écrire |
| **Clusters thématiques** | `skills/claude-seo/seo-cluster/SKILL.md` | Organiser les articles autour de vos 6 pôles de formation et de vos 3 livres numériques |
| **Rigueur scientifique** | `skills/scientific-skills/scientific-writing/SKILL.md` | Rédiger avec précision (INCI, pH, températures, HLB, BPL) sans jamais inventer de doses ou d'études |
| **Esprit critique labo** | `skills/scientific-skills/scientific-critical-thinking/SKILL.md` | Vérifier la cohérence des mécanismes physico-chimiques (émulsions, conservateurs, actifs dermocosmétiques) |
| **Contrôle qualité & BPL** | `skills/scientific-skills/analytical-method-validation/SKILL.md` | Intégrer les points de contrôle qualité, stabilité accélérée et Bonnes Pratiques de Laboratoire |
| **Copywriting & CTA** | `skills/marketing-skills/copywriting/SKILL.md` | Écrire des titres accrocheurs, des introductions claires et des appels à l'action vers `/courses` et `/books` |
| **Relecture (7 passes)** | `skills/marketing-skills/copy-editing/SKILL.md` | Polir le style, éliminer les lourdeurs et renforcer la clarté du texte persan ou français |
| **Audit E-E-A-T & YMYL** | `skills/claude-seo/seo-content/SKILL.md` | Vérifier les signaux d'expertise, d'expérience de laboratoire et nettoyer les tournures IA typiques |
| **Optimisation GEO (IA)** | `skills/claude-seo/seo-geo/SKILL.md` | Structurer les réponses pour être cité par ChatGPT Search, Perplexity et Google AI Overviews |
| **Schema.org JSON-LD** | `skills/claude-seo/seo-schema/SKILL.md` | Générer les schémas `Article`, `BlogPosting`, `Course`, `Book`, `FAQPage` |

---

## 2. Packs UI/UX (déjà installés)

| Dossier | Origine (GitHub) | Rôle |
|---|---|---|
| `pro-max-ui-ux-pro-max/` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ⭐ Intelligence de design (styles, palettes, polices, UX, icônes, stacks). Moteur de recherche local : `scripts/search.py` |
| `pro-max-design-system/` | idem | Architecture de tokens de design (primitifs → sémantiques → composants) |
| `pro-max-brand/` | idem | Cohérence de marque (identité, voix, contrôles) |
| `pro-max-design/` | idem | Logos, bannières, images sociales, CIP |
| `pro-max-banner-design/` | idem | Bannières web / réseaux sociaux |
| `pro-max-slides/` | idem | Présentations HTML |
| `pro-max-ui-styling/` | idem | Patterns shadcn/ui + Tailwind (polices canvas non incluses) |
| `emil-kowalski-animate/` | [delphi-ai/animate-skill](https://github.com/delphi-ai/animate-skill) | Animations Next.js/React d'après le cours « Animations on the Web » d'Emil Kowalski |
| `jakub-krehel/` | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | Suite `better-*` : revue croisée accessibilité / layout / texte / typo / couleurs / polish |

---

## 3. Licences

Tous les packs de skills sont sous licence **MIT** :
- UI/UX Pro Max : `skills/LICENSE-ui-ux-pro-max`
- Jakub Krehel : `skills/jakub-krehel/_meta/LICENSE`
- Claude SEO : `skills/claude-seo/_meta/LICENSE`
- Marketing Skills : `skills/marketing-skills/_meta/LICENSE`
- Scientific Agent Skills : `skills/scientific-skills/_meta/LICENSE.md`
