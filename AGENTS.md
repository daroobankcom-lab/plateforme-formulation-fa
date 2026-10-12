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

### 5. Code, sécurité et qualité → `skills/nextjs/`, `skills/eslint/`, `skills/prettier/`, `skills/dompurify/`, `skills/helmet/`
- Pages, layouts, routes et Server Actions : `nextjs/SKILL.md` (Server par défaut, `await params`, `force-dynamic`).
- Tout HTML venant d'une source non fiable : `dompurify/SKILL.md` (aucun `dangerouslySetInnerHTML` non nettoyé).
- En-têtes HTTP / CSP : `helmet/SKILL.md` (le site n'est pas Express : appliquer via `next.config.ts` → `headers()`).
- Lint et formatage : `eslint/SKILL.md` et `prettier/SKILL.md`.

## 🧭 Conventions du projet (à respecter)

- **RTL partout** : `direction: rtl` ; utiliser les propriétés logiques (`margin-inline-start`,
  `inset-inline-end`, `padding-inline`) plutôt que `left/right` ; tester les miroirs.
- **Langue du contenu : persan** (fa). Les textes d'UI restent en persan, les commentaires
  de code peuvent être en français.
- **Police** : Vazirmatn (`@fontsource/vazirmatn`), importée dans `app/layout.tsx`.
- **Palette (tokens existants)** : `--pine #1e5c4f` (primaire), `--brass #a67c34` (accent),
  fonds `--paper #faf7f2` / `--cream #f4ecdd`, texte `--ink #22302b`. Rayons : 14px / 9px.
  Esthétique « naturel / laboratoire / élégant » — pas de style ludique.
- **Sécurité** : prix fixés côté serveur (`lib/purchase.ts`), fichiers de livres servis via
  route protégée, jamais dans `public/`. Ne jamais committer `data/users.json`,
  `data/purchases.json`, `.env`.
- **Accessibilité minimum** : contrastes ≥ 4.5:1, focus visible, cibles ≥ 44px, libellés
  de formulaires explicites.

## ✅ Checklist avant de livrer une modification d'UI

1. `npx tsc --noEmit` passe (et `npm run build` si possible).
2. Contraste, focus clavier et cibles tactiles vérifiés (better-accessibility).
3. Animations : `transform`/`opacity` uniquement + `prefers-reduced-motion`.
4. RTL : rendu vérifié en miroir, pas de `left/right` physiques ajoutés.
5. Aucun hex brut dans les composants — utiliser les tokens de `globals.css`.
