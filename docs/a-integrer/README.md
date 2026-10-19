# À intégrer — modifications SEO touchant au code

Ce dossier contient les optimisations qui **ne peuvent pas** être faites dans les
seuls fichiers de contenu, parce qu'elles résident dans des composants React.

Elles sont fournies **prêtes à intégrer** : fichier complet ou bloc de code à
remplacer, avec l'emplacement exact. Rien n'a été appliqué à l'application :
à vous de valider et d'intégrer.

| Fichier | Nature | Impact |
|---|---|---|
| `Footer.tsx` | Fichier complet à copier | Accueil absent du pied de page ; 8 liens vers les pages à intention commerciale |
| Patch 1 — `app/blog/[slug]/page.tsx` | Bloc de code à remplacer | **77 articles orphelins → 0** |
| Patch 2 — `components/BlogCatalog.tsx` | Une ligne à modifier | 89 articles invisibles depuis le hub du blog |

---

## 1. `Footer.tsx` — fichier complet

**Destination :** remplacer `components/Footer.tsx`.

Le fichier `Footer.tsx` fourni dans ce dossier est complet et prêt à l'emploi.

**Ce qui change :**

1. **Le bloc de marque devient un lien vers l'accueil.** Il ne l'était pas : la
   page d'accueil ne figurait donc dans aucun pied de page du site.
2. **Deux colonnes ajoutées** : « دوره‌های پرطرفدار » et « کتاب‌های مرجع ».
   L'audit a montré que les fiches cours et livres — c'est-à-dire les pages à
   intention commerciale — ne recevaient **aucun** lien depuis le pied de page,
   alors que ce dernier figure sur les 210 pages du site.
3. **Les cibles ont été choisies depuis les données réelles** : les cours de
   niveau « مبتدی / همه سطوح » (meilleures portes d'entrée) et les ouvrages les
   plus complets par pagination. Aucun choix arbitraire.

**Résultat attendu :** 8 liens internes supplémentaires vers des pages à
intention commerciale, diffusés sur l'ensemble du site.

> Remarque : les titres de colonnes restent en `<h3>`. Avec six colonnes, le
> pied de page compte désormais six `<h3>` sur chaque page. Si vous souhaitez
> que les intertitres de contenu ne soient pas concurrencés, ces libellés
> peuvent être passés en simples `<div>` — c'est un choix à faire, non un défaut.

---

## 2. Patch — articles orphelins (le défaut le plus important)

**Constat mesuré :** sur les 113 articles, **77 ne reçoivent aucun lien interne**
depuis le contenu d'une autre page. Ils ne sont atteignables que par le sitemap.
Un article sans lien entrant transmet peu de popularité et se fait explorer
rarement.

**Cause :** dans `app/blog/[slug]/page.tsx`, les « articles liés » sont choisis
ainsi :

```tsx
const tous = lireArticles();
const autresMemeCat = tous.filter((a) => a.slug !== slug && a.categorie === article.categorie);
const autres = (
  autresMemeCat.length >= 3 ? autresMemeCat : tous.filter((a) => a.slug !== slug)
).slice(0, 3);
```

Les catégories sont très inégales (39 articles en dermocosmétique, 8 en
savonnerie). Dès qu'une catégorie compte au moins trois articles, **ce sont
toujours les trois mêmes** qui sont mis en avant et les autres ne sont jamais
cités.

**Fichier :** `app/blog/[slug]/page.tsx`
**Remplacer le bloc ci-dessus par :**

```tsx
const tous = lireArticles();
const total = tous.length;
const rang = Math.max(0, tous.findIndex((a) => a.slug === slug));

// 1) Deux voisins « en anneau » : l'article de rang N cite ceux de rangs N+1
//    et N+2 (modulo le nombre total). Dans un anneau, CHAQUE article est cité
//    par exactement deux autres — donc aucun article ne reste orphelin.
const anneau = [tous[(rang + 1) % total], tous[(rang + 2) % total]].filter(Boolean);

// 2) Deux articles de la même catégorie, pour la pertinence thématique.
const thematiques = tous.filter(
  (a) => a.slug !== slug && a.categorie === article.categorie,
);

// 3) Fusion sans doublon : l'anneau passe en premier, car c'est lui qui
//    garantit la couverture ; la pertinence thématique complète ensuite.
const vus = new Set([slug]);
const autres = [];
for (const a of [...anneau, ...thematiques, ...tous]) {
  if (autres.length >= 3) break;
  if (a?.slug && !vus.has(a.slug)) {
    vus.add(a.slug);
    autres.push(a);
  }
}
```

**Résultat attendu :** chaque article reçoit au moins deux liens entrants.
**77 articles orphelins → 0.**

**Vérification après intégration :**

```bash
node scripts/audit-seo-pages.mjs
# la ligne « Pages orphelines » doit afficher (0)
```

---

## 3. Patch — hub du blog

**Constat mesuré :** la page `/blog` n'expose que **24 articles sur 113** dans le
HTML initial (`const [limite, setLimite] = useState(24);`). Les 89 autres
apparaissent après un clic sur « نمایش مقالات بیشتر ». Les moteurs qui n'exécutent
pas le JavaScript ne les découvrent donc pas depuis le hub.

**Fichier :** `components/BlogCatalog.tsx`, ligne 23
**Remplacer :**

```tsx
const [limite, setLimite] = useState(24);
```

**par :**

```tsx
// Le hub doit exposer suffisamment d'articles pour que les moteurs découvrent
// l'ensemble du corpus sans interaction. Le bouton « نمایش مقالات بیشتر » est
// conservé pour le confort de lecture.
const [limite, setLimite] = useState(60);
```

**Alternative si vous préférez ne rien changer à l'affichage :** conservez
`useState(24)` et rendez tout de même les 113 liens présents dans le HTML, en
masquant les excédentaires par une classe CSS (`display: none` sous condition).
Les liens restent explorables tout en préservant l'ergonomie actuelle.

---

## 4. Ordre d'intégration conseillé

1. `Footer.tsx` — sans risque, aucune dépendance.
2. Patch 2 (`app/blog/[slug]/page.tsx`) — le plus bénéfique.
3. Patch 3 (`components/BlogCatalog.tsx`) — une ligne.

Après chaque étape :

```bash
npm run typecheck          # doit retourner 0 erreur
npm run build              # doit réussir
node scripts/audit-seo-pages.mjs   # relève l'évolution
```

> ⚠️ Ces trois modifications n'ont **pas** été appliquées à l'application.
> Les optimisations portant uniquement sur le contenu (articles, livres, cours,
> FAQ) ont, elles, déjà été appliquées et sont dans `data/*.json`.
