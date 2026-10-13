# AGENTS.md — Instructions pour agents (Arena AI, Claude Code, etc.)

Projet : **پلتفرم فرمولاسیون** — plateforme éducative persane (RTL) de formation à la
formulation cosmétique : cours, boutique de livres numériques, blog, comptes utilisateur et
admin. Stack : **Next.js 16 (App Router) + React 19 + TypeScript**, CSS maison
(`app/globals.css`), aucune base de données externe (JSON dans `data/`), Docker-ready.
Un site jumeau français existe sur le même compte GitHub (`plateforme-formulation` version fr).

## 🎨 Skills UI/UX installés (dossier `skills/`)

Ce dépôt embarque des **skills de conception** à consulter pour tout travail d'interface.
**Règle : avant toute création ou modification de composant/page/styling, lire le SKILL.md
pertinent dans `skills/`** (voir l'index dans `skills/README.md`).

### 1. Audit ou amélioration d'une page → suite Jakub Krehel (`skills/jakub-krehel/`)
- Point d'entrée : `better-interface/SKILL.md` (revue croisée : accessibilité, layout,
  texte, typographie, couleurs, polish).
- Chaque domaine a son skill : `better-accessibility`, `better-layout`, `better-writing`,
  `better-typography`, `better-colors`, `better-ui`.
- Revue d'un diff/PR : `interface-review`. Variants d'un composant : `variant`.
- Les règles sont basées **preuves** (WCAG, heuristiques), pas sur le goût — respecter
  les choix délibérés du projet.

### 2. Décisions de design (style, palette, police, stack) → `skills/pro-max-ui-ux-pro-max/`
Moteur de recherche local (Python 3, sans dépendances) — **toujours l'appeler par chemin
relatif à la racine du dépôt** :

```bash
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "<requête 2-5 termes>" --domain <domaine>
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "<requête>" --stack nextjs
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "<produit industrie mots-clés>" --design-system
```

Domaines : `style, color, chart, landing, product, ux, typography, google-fonts, icons, gsap, react, web`.
Pour la persistance d'un système de design : ajouter `--persist --output-dir .`.

### 3. Animations / transitions → `skills/emil-kowalski-animate/SKILL.md`
Règles d'or : entrée `ease-out` 200-300 ms, sortie `ease-in` 150-200 ms, déplacement
`ease-in-out` 200-300 ms, hover ~150 ms ; animer uniquement `transform`/`opacity` ;
toujours fournir `prefers-reduced-motion`. Exemples prêts : `examples/*.tsx`.

### 4. Tokens / système de design → `skills/pro-max-design-system/SKILL.md`
Trois couches : primitifs → sémantiques → composants. Le site utilise déjà des tokens CSS
dans `app/globals.css` — les étendre, ne pas les contourner (pas de hex bruts dans les
composants).

### 5. Motion design → `skills/design-motion-principles/SKILL.md`
Deux modes, choisis automatiquement selon la demande : **create** (`workflows/create.md`)
pour construire un composant animé, **audit** (`workflows/audit.md`) pour auditer les
animations existantes. Complète `emil-kowalski-animate` : celui-là donne les valeurs
(easing, durées), celui-là donne l'intention et la revue anti-slop.

### 6. Direction artistique « anti-slop » → `skills/taste-skill/`
Index rapide : `skills/taste-skill/llms.txt`. À utiliser quand on **crée une page de
vente, un portfolio ou qu'on refait l'existant** — son rôle est d'éviter le design IA
générique et d'inférer la bonne direction avant de coder.
Points d'entrée selon la tâche :
- `taste-skill/SKILL.md` (`design-taste-frontend`) — skill principal : briefs, 3 cadrans
  (VARIANCE / MOTION / DENSITY), garde-fous.
- `redesign-skill/SKILL.md` — auditer un projet existant avant de le refaire.
- `image-to-code-skill/SKILL.md` — depuis une image/référence, produire le code.
- `soft-skill/`, `minimalist-skill/`, `brutalist-skill/` — directions « premium discret »,
  éditoriale, ou brute. **À appliquer avec discernement** : l'esthétique du site est
  « naturel / laboratoire / élégant », pas minimaliste strict ni brutaliste. Si ces skills
  suggèrent de casser l'identité pine/brass, ne pas le faire.
- `output-skill/SKILL.md` — ne jamais livrer de code incomplet ni de placeholder.
---

## ✍️ Skills Blog, SEO, Marketing & Rigueur Scientifique (dossier `skills/`)

**Règle : avant toute rédaction d'article de blog (`data/articles.json` ou `/admin/distribution`),
optimisation SEO, ou rédaction de contenu scientifique/cosmétique, consulter les skills suivants :**

### 5. Stratégie éditoriale, Copywriting & Marketing → `skills/marketing-skills/` (`coreyhaines31/marketingskills`)
- **Stratégie de blog & clusters thématiques** : `skills/marketing-skills/content-strategy/SKILL.md`
  (choisir les sujets par pôle de cours, passer la règle d'*Information-Gain*, relier chaque article aux cours/livres).
- **Rédaction & accroches** : `skills/marketing-skills/copywriting/SKILL.md`
- **Relecture & fluidité (7 sweeps)** : `skills/marketing-skills/copy-editing/SKILL.md`
- **SEO IA & moteurs génératifs** : `skills/marketing-skills/ai-seo/SKILL.md`
- **Distribution sociale & emails** : `skills/marketing-skills/social/SKILL.md`, `skills/marketing-skills/emails/SKILL.md`
- **Conversion & offres (cours/livres)** : `skills/marketing-skills/cro/SKILL.md`, `skills/marketing-skills/offers/SKILL.md`

### 6. SEO éditorial, E-E-A-T, GEO & Schema.org → `skills/claude-seo/` (`AgriciDaniel/claude-seo`)
- **Point d'entrée SEO complet** : `skills/claude-seo/seo/SKILL.md`
- **Qualité de contenu & E-E-A-T (dermocosmétique/YMYL)** : `skills/claude-seo/seo-content/SKILL.md`
  et `skills/claude-seo/seo/references/eeat-framework.md`
- **Brief SEO avant rédaction** : `skills/claude-seo/seo-content-brief/SKILL.md`
- **Architecture de clusters & maillage interne** : `skills/claude-seo/seo-cluster/SKILL.md`
- **Optimisation GEO / AEO (citations IA)** : `skills/claude-seo/seo-geo/SKILL.md`
- **Données structurées JSON-LD (`Article`, `Course`, `Book`, `FAQPage`)** : `skills/claude-seo/seo-schema/SKILL.md`
- **SEO multilingue (FR ↔ FA)** : `skills/claude-seo/seo-hreflang/SKILL.md`
- **Scripts Python locaux de contrôle qualité** : `skills/claude-seo/scripts/content_quality.py`,
  `skills/claude-seo/scripts/content_humanize.py`, `skills/claude-seo/scripts/schema_generate.py`

### 7. Rédaction scientifique, Chimie & Laboratoire → `skills/scientific-skills/` (`K-Dense-AI/scientific-agent-skills`)
- **Rédaction scientifique rigoureuse (zéro invention de doses/études)** :
  `skills/scientific-skills/scientific-writing/SKILL.md`
- **Esprit critique & mécanismes physico-chimiques** :
  `skills/scientific-skills/scientific-critical-thinking/SKILL.md`
- **Contrôle qualité, BPL & validation analytique** :
  `skills/scientific-skills/analytical-method-validation/SKILL.md`
- **Normes ISO (ISO 22716 BPF cosmétiques) & conformité** :
  `skills/scientific-skills/iso-standards-readiness/SKILL.md`
- **Plans d'expériences & méthodologie de formulation** :
  `skills/scientific-skills/experimental-design/SKILL.md`
- **Revue de littérature & chimie médicinale/cosmétique** :
  `skills/scientific-skills/literature-review/SKILL.md`, `skills/scientific-skills/medchem/SKILL.md`

---
### 5. Direction esthétique de pages vitrines ou refonte → `skills/taste-skill/SKILL.md`
Skill Taste (v2 expérimental) : lire le brief, choisir une direction adaptée avant de coder,
éviter les mises en page génériques. À consulter pour landing pages et refontes, **pas**
pour les dashboards ou tableaux de données. Ses presets ne remplacent pas la charte
existante : conserver le persan RTL, Vazirmatn et les tokens du projet. Aucun changement
visuel n'est appliqué automatiquement.

### 6. Créer ou auditer du mouvement → `skills/design-motion-principles/SKILL.md`
Choisir le mode *Create* ou *Audit*, puis lire `workflows/create.md` ou
`workflows/audit.md` et les références adaptées. Pondérer les approches Emil Kowalski,
Jakub Krehel et Jhey Tompkins selon ce site éducatif ; rester sobre, accessible et
respecter `prefers-reduced-motion`. Ce skill est publié par Kyle Zantos et **inspiré**
des travaux de Jakub Krehel, pas un skill officiel de Jakub.
### 5. Code, sécurité et qualité → `skills/nextjs/`, `skills/eslint/`, `skills/prettier/`, `skills/dompurify/`, `skills/helmet/`
- Pages, layouts, routes et Server Actions : `nextjs/SKILL.md` (Server par défaut, `await params`, `force-dynamic`).
- Tout HTML venant d'une source non fiable : `dompurify/SKILL.md` (aucun `dangerouslySetInnerHTML` non nettoyé).
- En-têtes HTTP / CSP : `helmet/SKILL.md` (le site n'est pas Express : appliquer via `next.config.ts` → `headers()`).
- Lint et formatage : `eslint/SKILL.md` et `prettier/SKILL.md`.

## 🧭 Conventions du projet (à respecter)

- **RTL partout** : `direction: rtl` ; utiliser les propriétés logiques (`margin-inline-start`,
  `inset-inline-end`, `padding-inline`) plutôt que `left/right` ; tester les miroirs.
- **Langue du contenu : persan** (fa). Les textes d'UI et les articles de blog dans `data/articles.json`
  sont rédigés en persan naturel de laboratoire (avec les noms INCI entre parenthèses ou tels quels
  selon l'usage professionnel), les commentaires de code peuvent être en français.
- **Rigueur cosmétique & scientifique** : ne jamais inventer d'études cliniques, de pourcentages
  de dosage dangereux ou de promesses médicales ; toujours préciser les plages de pH, températures,
  compatibilités ioniques et tests de stabilité (Challenge Test, BPL).
- **Police** : Vazirmatn (`@fontsource/vazirmatn`), importée dans `app/layout.tsx`.
- **Palette (tokens actuels)** : `--pine #285c49` (primaire), `--brass #b88d51` (accent),
  fonds `--paper #f7f5ef` / `--cream #eeeae0`, texte `--ink #1c3029`. Rayons : 18px / 10px.
  Esthétique éditoriale « laboratoire botanique » — pas de style ludique. Voir
  `docs/REFONTE-UI-UX-DOCKER.md` pour les décisions de refonte.
- **Sécurité** : prix fixés côté serveur (`lib/purchase.ts`), fichiers de livres servis via
  route protégée, jamais dans `public/`. Ne jamais committer `data/users.json`,
  `data/purchases.json`, `.env`.
- **Accessibilité minimum** : contrastes ≥ 4.5:1, focus visible, cibles ≥ 44px, libellés
  de formulaires explicites.

## ✅ Checklist avant de livrer une modification

1. `npx tsc --noEmit` passe (et `npm run build` si possible).
2. Contraste, focus clavier et cibles tactiles vérifiés (better-accessibility).
3. Animations : `transform`/`opacity` uniquement + `prefers-reduced-motion`.
4. RTL : rendu vérifié en miroir, pas de `left/right` physiques ajoutés.
5. Aucun hex brut dans les composants — utiliser les tokens de `globals.css`.
6. Pour toute nouvelle page : la garde anti-slop de `taste-skill` est passée en revue
   (hiérarchie réelle, pas de mise en page tout centrée ni de dégradé générique).
6. Pour les articles de blog (`data/articles.json`) : structure JSON valide (`BlocArticle[]`),
   ton de laboratoire authentique, rigueur scientifique (`scientific-writing`), critères E-E-A-T
   (`seo-content`), et lien logique avec les cours (`data/courses.json`) ou livres (`data/books.json`).
