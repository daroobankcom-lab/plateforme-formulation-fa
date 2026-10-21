# Refonte d'identité visuelle — octobre 2026

Refonte complète de l'apparence de **toutes les pages** du site (CSS et structure visuelle
uniquement — aucune fonctionnalité modifiée : panier, comptes, téléchargements protégés,
admin, actions serveur, SEO, JSON-LD sont inchangés). Réalisée avec les skills UI/UX du dépôt
(`pro-max-ui-ux-ai`, `pro-max-design-system`, `redesign-skill`, `design-taste-frontend`,
`design-motion-principles`) après audit complet du site.

## 1. Nouvelle identité

**Principe** : une académie scientifique haut de gamme — pas de « template SaaS ».
Palette mesurée au contraste (toutes les paires texte ≥ 4.5:1, la plupart ≥ 7:1).

| Rôle | Token | Valeur |
|---|---|---|
| Fond « porcelaine » | `--bg` | `#fdfcf9` → dégradés vers `#d9d2bf` |
| Vert forêt (primaire) | `--primary` = `--forest-600` | `#1d5648` (900 `#0b1f1a`, 950 `#071512`) |
| Accent safran (achat / détails) | `--accent` = `--saffron-500` | `#d99a2b` ; texte encre `--on-accent` |
| Laiton (filets, marque) | `--brass` | `#b8862b` |
| Danger (argile) | `--danger` | `#a03024` |
| Encre de texte | `--text` | `#101f1b` |
| Surfaces inverses | `--inverse-bg / panel / fg / muted / border` | forêt sombre + `#f2efe4` |

- **Un seul accent chaud** (safran) posé sur des verts profonds : c'est ce qui rend
  l'ensemble « éditorial premium » plutôt que bariolé.
- **Typographie** : Vazirmatn 400–900 (locale, `@fontsource`, aucune CDN — CSP stricte).
  Titres `clamp()` avec `font-variation-settings`, `text-wrap: balance` sur les titres courts.
- **Chiffres persans** : les nombres d'interface passent par `lib/persan.ts` ; les prix
  des catalogues restent formatés à la source.
- **Grain** : `--grain` (data-URI SVG) en overlay `mix-blend-mode` sur les héros sombres —
  la texture « papier » qui casse l'aspect aplat numérique.

## 2. Système de composants (`app/globals.css`, ~1900 lignes)

Trois couches : primitifs (échettes forest/saffron/clay) → sémantiques
(`--primary`, `--accent`, `--inverse-*`…) → composants (`.btn`, `.card`, `.panel`,
`.badge`, `.pill`, `.hero`…). Les anciennes variables (pine/crème/laiton) restent
définies comme **alias** pour toute référence oubliée.

Éléments réutilisables créés pendant la refonte :

- **Héros** : `.hero` (sombre, image + scrim + grain), variantes `.hero--plain`, `.hero--fiche`.
- **Cartes** : `.card` (lift -4px au survol, bordure qui se colore), `.feature-card`,
  `.quote-card`, `.kpi`, `.row-card`, `.adm-tile`.
- **Sections sombres** : `.section--pine`, `.strip` (bandeau de stats 4 cellules).
- **Fiches cours/livre** : `.fiche-grid` + `.price-box` collant, `.toc-row` (chapitres).
- **Blog** : `.article-head / .article-content / .article-figure / .article-cta / .article-related`.
- **Listes** : `.page-hero` + chips de filtre (scoped dans chaque catalogue), pagination
  RTL (`.page-num.is-active` = forêt pleine, jamais le trou noir de l'ancien style).
- **Formulaires** : `.field` 16px (anti zoom iOS), focus-ring `rgba(42,107,87,.16)`,
  erreurs `.field__error` argile ; `.auth-shell / .auth-card` pour login/register/admin.
- **Boutons** : `.btn--gold` (remplissage safran, texte encre 6.98:1), `.btn--primary`
  (forêt), `.btn--ghost`, `.btn--outline-light`, `.btn--danger`, taille `.btn--sm`.
- **États vides / résultats** : `.empty-box`, `.result-hero`, `.result-badge`, `.notice`.
- **Admin** : shell dédié `.adm-*` (sidebar sombre, brand, nav avec `aria-current` doré,
  grille responsive qui s'effondre en rangee scrollable sur mobile), `.adm-details` natif
  pour les actions de distribution, `.table-scroll` + `min-inline-size` sur les tableaux.

## 3. Couverture des pages

Toutes les pages ont été réécrites ou re-stylées : accueil, cycles de cours (liste + fiche +
2 pages modes), librairie (liste, fiche, confirmation), blog (liste paginée + article),
à-propos, contact (formulaire + cartes info), FAQ, 404, panier, checkout succès/échec,
compte, login/register, mentions légales + confidentialité (`.prose .legal-body`),
et les 7 fichiers admin (dashboard, cours, livres, commandes, utilisateurs, distribution,
login). `app/not-found.tsx` est un composant autonome (il n'y a pas de `page.tsx`).

## 4. Règles respectées (AGENTS.md)

- RTL partout : **propriétés logiques uniquement** (`margin-inline`, `inset-inline`…),
  `dir="rtl"` + `lang="fa"` vérifiés sur chaque rendu.
- Animations : `transform`/`opacity` seulement ; `prefers-reduced-motion` désactive
  lifts, transitions et animations (bandeau scroll, chevron, rotation résumé admin).
- Cibles ≥ 44px ; focus visibles ; contrastes ≥ 4.5:1 (script de mesure à la conception).
- Aucune couleur brute hors `globals.css` (exception assumée : la carte `TEINTES` de
  `BookCover.tsx` qui génère les dégradés SVG des couvertures, commentée sur place).
- Aucun fichier de police externe : `@fontsource/vazirmatn` uniquement (CSP `style-src
  'self'` stricte, pas de Google Fonts).

## 5. Vérifications effectuées

- `npx tsc --noEmit` : 0 erreur. `npm run build` : OK, toutes les routes.
- Balayage HTTP de 19 routes (liste + fiches dynamiques) : 200 partout, `/admin` → 307 login.
- Audit statique classes/variables : **aucune classe utilisée sans définition CSS, aucune
  `var(--…)` non déclarée** (script de vérification sur le HTML rendu).
- `npm run seo:audit` : 0 lien mort, 0 titre dupliqué, 0 problème SEO (les 2 pages sans
  JSON-LD signalées sont `cart`/`checkout`, comme avant la refonte).
- Les captures puppeteer locales ne sont pas exécutables dans cet environnement (binaire
  Chrome absent, téléchargement bloqué) — lancer `npm run test:visual` sur un poste
  connecté pour la revue pixel.
