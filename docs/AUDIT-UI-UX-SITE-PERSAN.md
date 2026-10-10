# 🔍 Audit UI/UX — Site persan (پلتفرم فرمولاسیون)

**Réalisé avec :** skills `better-interface` / `better-colors` / `better-accessibility` /
`better-typography` / `better-ui` (Jakub Krehel), `animate` (Emil Kowalski) et le moteur
`ui-ux-pro-max` — voir [`GUIDE-SKILLS-ARENA.md`](./GUIDE-SKILLS-ARENA.md).

**Périmètre :** page d'accueil, catalogue de cours, boutique livres, header/footer,
formulaires (login), pages formations (présentiel / à distance), contact, FAQ.
**Méthode :** revue par domaine (accessibilité → layout → typographie → couleurs → polish),
mesures de contraste WCAG, recherche de guidelines dans `ui-ux-pro-max`.

---

## Constats et corrections appliquées

### 🔴 Critique

| # | Domaine | Constat (preuve) | Correction |
|---|---|---|---|
| 1 | **Couleurs** (WCAG 1.4.3) | `.btn--gold` : blanc sur `#a67c34` = **3.78:1** < 4.5:1 — tous les CTA dorés (accueil, cours, formations) échouaient | Base `--brass-d #7a5620` = **6.60:1** ✓, hover `#5f4319` = 9.12:1 ✓ |
| 2 | **Accessibilité** (WCAG 2.4.7) | Aucun style `:focus-visible` : utilisateurs clavier sans indicateur visible sur liens, boutons, chips, summary | Anneau global `outline: 2px solid var(--focus-ring)` + offset 2px, couleur claire sur fonds sombres (sections pine, footer) |

### 🟠 Majeur

| # | Domaine | Constat | Correction |
|---|---|---|---|
| 3 | **Typographie persane** | `letter-spacing` appliqué à du texte persan (`.eyebrow` 0.12em, sous-titre header 0.05em, `th` 0.04em) — **casse la ligature de l'écriture arabe** | Supprimé partout (0) |
| 4 | **Motion** (WCAG 2.3.3) | Aucun support `prefers-reduced-motion` alors que cartes/boutons/menu s'animent | Bloc global `reduce` : animations et transitions quasi instantanées |
| 5 | **Interaction** (WCAG 2.5.8 / hit-areas) | Cibles tactiles sous-dimensionnées : chips de filtre ~31px, liens nav ~36px, burger 42px | Chips min-height 40px + padding 9/16, nav via `.nav-link` min-height 44px, burger 44×44 |

### 🟡 Moyen

| # | Domaine | Constat | Correction |
|---|---|---|---|
| 6 | **UI polish** | Emojis utilisés comme icônes (🧪📚🎓♾️⚡🔒…) — anti-pattern « emoji as icons », rendu incohérent selon la plateforme | Composant `components/Icon.tsx` : 12 icônes SVG inline (tracés style Lucide, `currentColor`), appliqué sur accueil, cours, livres, compte, contact, formations |
| 7 | **Motion** (skill animate) | Transitions `ease` génériques, aucun feedback d'appui | Variables `--ease-out-quint` / `--ease-out-cubic` ; press feedback `.btn:active { scale(0.97) }` ; cartes 200ms ease-out-quint ; menu mobile : entrée fade+slide 240ms ease-out |
| 8 | **Layout** | Hero : padding inline fixe `96px 22px 88px` — énorme sur mobile | Classe `.hero` : `clamp(56px, 9vw, 96px)` adaptatif |
| 9 | **Accessibilité ARIA** | Burger sans état, chips de filtre sans état pressé | `aria-expanded` + `aria-controls` sur le burger ; `aria-pressed` sur chaque chip |
| 10 | **FAQ** | `<summary>` par défaut : cible tactile fine, pas d'indicateur d'ouverture | Classe `faq-item` : chevron doré rotatif (45° → 225°), cible élargie, focus visible |

### ℹ️ Vérifié — conforme (pas de changement)

- **Contrastes** : texte `--mut` 5.04:1 (papier) / 4.59:1 (crème) / 5.39:1 (blanc) ✓, liens pine 7.28:1 ✓, hero 6.23–10.68:1 ✓, badges 5.59:1 ✓, footer 12.21:1 ✓
- **Skip-link** présent et fonctionnel (RTL) ✓ — **libellés de formulaires** explicites ✓ — **états de chargement** sur boutons d'achat/connexion ✓ — **erreurs `role="alert"`** ✓ — **grilles responsive** (4→2→1) ✓ — **prix côté serveur** ✓
- **Directive respectée** : palette « pin/laiton/crème » conservée (choix délibéré du projet), pas de changement de stack

## Guidelines Pro Max consultées

- `search.py "touch target size focus visible" --domain ux` → cibles 44pt/48dp, focus obligatoire
- Priorités 1-3 du skill : accessibilité, interaction tactile, performance — alignées avec les constats 1, 2, 5

## Validation

- `npx tsc --noEmit` ✓ — `npm run build` ✓ (43 pages) — HTTP 200 sur les 10 pages principales ✓
- CSS servi vérifié : 10 règles `focus-visible`, `prefers-reduced-motion`, 4 usages d'easings, `btn--gold` corrigé ✓

## Pistes pour la suite (non traitées ici)

1. **Fiches produit cours/livres** : hiérarchie visuelle du bloc prix + bouton (better-ui)
2. **Panier/paiement** : micro-copy des états d'erreur (better-writing)
3. **Images** : le hero utilise un JPG non optimisé — passer en AVIF/WebP + `priority` (perf, priorité 3 Pro Max)
4. **Mode sombre** : tokens sémantiques à prévoir (better-colors / design-system)
5. **Vidéos de survol** des extraits de cours avec animations d'entrée en cascade (animate — stagger)
