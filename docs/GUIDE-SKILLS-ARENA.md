# 🎨 Guide — Utiliser les skills UI/UX avec l'agent Arena

Ce guide explique comment **utiliser les skills installés** (UI/UX Pro Max, Taste Skill,
Design Motion Principles, Emil Kowalski et Jakub Krehel) avec l'agent Arena pour améliorer
vos sites, en persan d'abord, puis en français.

---

## 1. Ce qui a été installé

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

Arena Agent Mode travaille directement dans votre dépôt GitHub cloné. Le mécanisme :

```
┌─────────────┐     lit automatiquement      ┌──────────────────────────┐
│ Agent Arena │ ───────────────────────────▶ │ AGENTS.md (racine du dépôt)│
└─────────────┘                              └────────────┬─────────────┘
                                                          │ oriente vers
                                                          ▼
                                             ┌──────────────────────────┐
                                             │ skills/ (SKILL.md + refs) │
                                             └──────────────────────────┘
```

1. **`AGENTS.md`** (racine) est lu par l'agent au début de chaque session : il lui dit
   *quand* et *comment* consulter les skills, et rappelle les conventions du site
   (RTL, palette, sécurité).
2. **`skills/`** contient les guides eux-mêmes. L'agent les ouvre selon la tâche.
3. **`skills/pro-max-ui-ux-pro-max/scripts/search.py`** est un moteur de recherche
   utilisable directement (Python 3, aucune dépendance).

> 💡 Il n'y a **rien à configurer côté Arena** : tant que les fichiers sont dans le dépôt,
> chaque session y a accès. Pensez à commiter et pousser le dossier `skills/` + `AGENTS.md`.

## 3. Vos premiers prompts avec l'agent Arena

Ouvrez simplement une conversation Arena sur le dépôt et demandez, par exemple :

### 🔍 Audit (commencez par là)
```
Fais un audit UI/UX complet de la page d'accueil avec le skill better-interface,
puis corrige les problèmes critiques trouvés.
```
```
Audite l'accessibilité (better-accessibility) des formulaires : login, register, contact.
```

### 🎨 Améliorations ciblées
```
Améliore la typographie du blog avec better-typography (échelle, interlignage, lecture RTL).
```
```
Utilise better-ui pour polir les cartes de cours : ombres, rayons, états hover/focus.
```
```
Vérifie tous les contrastes de couleurs avec better-colors et corrige ceux sous 4.5:1.
```

### ✨ Animations (Emil Kowalski)
```
Ajoute des animations subtiles sur les cartes et boutons avec le skill animate
d'Emil Kowalski : hover lift, press feedback, et respecte prefers-reduced-motion.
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

### 🇮🇷 / 🇫🇷 Les deux sites
L'agent travaille sur le dépôt de la session. Pour le site persan : session ouverte sur
`plateforme-formulation-fa` (c'est le cas ici). Pour le site français : ouvrez une session
Arena sur ce dépôt-là et **ajoutez-y le même dossier `skills/` + `AGENTS.md`**
(l'agent peut le faire pour vous : « Installe les skills UI/UX comme dans le repo persan »).

## 4. Utiliser le moteur de recherche Pro Max à la main (optionnel)

Depuis la racine du dépôt :

```bash
# Guidelines UX sur un sujet précis
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "form validation error" --domain ux

# Spécifique Next.js
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "server components hydration" --stack nextjs

# Générer une direction visuelle complète (et la sauvegarder dans design-system/)
python3 skills/pro-max-ui-ux-pro-max/scripts/search.py "cosmetic education premium natural" \
  --design-system --persist --output-dir .
```

## 5. Maintenance

- **Mettre à jour un skill** : voir la commande dans `skills/README.md`.
- **Ajouter un skill** : créez `skills/mon-skill/SKILL.md` (frontmatter `name` +
  `description`, puis le guide en Markdown) et référencez-le dans `AGENTS.md`.
- **Taille** : le dossier `skills/` fait environ 6 Mo ; les nouveaux skills ajoutent
  seulement du Markdown et des modèles HTML. Les polices canvas de `ui-styling` ont été
  volontairement exclues (utiles seulement pour générer des maquettes image).

## 6. Limite connue

Les skills sont des **guides de connaissance**, pas des logiciels : ils orientent les
choix et les revues de l'agent. Ils n'installent rien, ne touchent pas à votre code seuls,
et ne remplacent pas vos tests. Toujours vérifier le rendu (Docker : `docker compose up`,
ou `npm run dev`) après une modification.
