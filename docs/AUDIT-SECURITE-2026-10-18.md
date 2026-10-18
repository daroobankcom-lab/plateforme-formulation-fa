# 🔒 Audit technique complet — کاسمتیک‌پرو (plateforme-formulation-fa)

**Date :** 18 octobre 2026
**Dépôt :** `daroobankcom-lab/plateforme-formulation-fa`
**Branche de travail :** `arena/81da5b8b-plateforme-formulation-fa`
**Fusionné dans :** `main` — [PR #9](https://github.com/daroobankcom-lab/plateforme-formulation-fa/pull/9),
commits [`6fdda33`](https://github.com/daroobankcom-lab/plateforme-formulation-fa/commit/6fdda33)
et [`aebe61a`](https://github.com/daroobankcom-lab/plateforme-formulation-fa/commit/aebe61a),
commit de fusion [`3e02961`](https://github.com/daroobankcom-lab/plateforme-formulation-fa/commit/3e02961).
**Périmètre :** code applicatif, architecture, sécurité, performances — 40 routes, 14 API,
31 cours, 55 livres, 113 articles.

**Deux phases :**
- **Partie 1** — sécurité, programmation, performances (sections 1 à 9).
- **Partie 2** — audit conduit avec les 20 paquets de compétences présents dans `skills/`
  (320 fichiers `SKILL.md`) : `dompurify`, `helmet`, `nextjs`, `claude-seo`,
  `pro-max-design-system`, `jakub-krehel/better-colors`… (section 10).

---

## 0. Cadrage — une précision importante avant toute chose

La demande mentionnait **Redis, Directus et PostgreSQL**. Après vérification exhaustive
(`docker-compose.yml`, `Dockerfile`, `package.json`, l'ensemble de `lib/`, les fichiers
d'environnement et le code source), **ces trois services n'existent pas dans ce projet** :

| Service demandé | Présence | Réalité du projet |
|---|---|---|
| **PostgreSQL** | ❌ Absent | Aucune base de données. Tout est stocké en fichiers **JSON** dans `data/` (`books.json`, `courses.json`, `articles.json`, `users.json`, `orders.json`, `purchases.json`, `carts.json`, `messages.json`, `distribution.json`). |
| **Redis** | ❌ Absent | Aucun cache externe. Un cache **en mémoire du processus** a été ajouté par cet audit (voir §3.6). |
| **Directus** | ❌ Absent | Pas de CMS headless. Le contenu éditorial est géré par le panneau `/admin` et écrit directement dans les fichiers JSON. |
| **Autre service** | — | Un seul conteneur (`web`, Next.js). Interaction externe : l'API **OmniRoute** (génération de variantes d'articles) et 8 connecteurs de diffusion (Telegram, WordPress, LinkedIn, Mastodon, Bluesky, DEV, Discord, Slack). |

**Conséquence directe sur le vocabulaire du rapport :** là où un site classique parlerait
d'« injection SQL », de « durcissement de PostgreSQL » ou de « configuration de Redis »,
les risques équivalents sont ici : **écriture non atomique dans les fichiers JSON**,
**perte de données sur arrêt brutal**, **absence de cache** et **validation des entrées
de l'API**. C'est sur ces points que portent les correctifs.

---

## 1. Périmètre examiné

### 1.1 Pages (40 routes, toutes testées)

**Publiques :** `/`, `/about`, `/courses`, `/courses/[slug]`, `/books`, `/books/[slug]`,
`/blog`, `/blog/[slug]`, `/in-person`, `/distance-learning`, `/contact`, `/faq`,
`/terms`, `/privacy`, `/sitemap.xml`, `/robots.txt`, page 404.

**Compte :** `/login`, `/register`, `/account`, `/cart`, `/checkout/echec`,
`/checkout/succes/[ref]`, `/books/confirmation/[slug]`.

**Administration (5 sections) :** `/admin/login`, `/admin`, `/admin/books`,
`/admin/distribution`, `/admin/orders`, `/admin/users`.

### 1.2 API (14 routes)

`POST /api/auth/login`, `POST /api/auth/register`, `POST /api/auth/logout`,
`GET /api/auth/me`, `POST /api/purchase`, `GET /api/account`,
`GET /api/books/download/[slug]`, `GET|POST|DELETE /api/cart`, `POST /api/checkout`,
`GET /api/covers/[slug]`, `GET /api/orders/[ref]`, `GET /api/payment/callback`.

### 1.3 Couches logicielles

`lib/` : `auth`, `store`, `users`, `catalog`, `cart`, `orders`, `purchase`, `payment`,
`files`, `distribution`, `seo`. `components/` : 10 composants. `app/admin/actions.ts` :
12 actions serveur.

---

## 2. Vulnérabilités et défauts identifiés

Gravité : 🔴 critique · 🟠 élevée · 🟡 moyenne · 🔵 faible.

| # | Gravité | Composant | Constat | Preuve |
|---|---|---|---|---|
| 1 | 🔴 | `/api/payment/callback` | **Contrôle d'accès absent.** N'importe qui pouvait valider une commande. Les références étaient séquentielles (`ORD-2026-00001`, `00002`…) donc énumérables en une boucle. | Testé : `GET /api/payment/callback?ref=ORD-2026-00001` sans session → **307 vers `/checkout/succes/...`**. |
| 2 | 🔴 | Aucune route | **Absence totale d'en-têtes de sécurité** : pas de CSP, pas de `X-Frame-Options`, pas de `X-Content-Type-Options`, pas de HSTS, pas de `Referrer-Policy`. | Mesuré avant correctif : aucun de ces en-têtes dans la réponse. |
| 3 | 🟠 | `/api/auth/login`, `/admin/login` | **Aucune limitation de débit** → force brute illimitée sur les mots de passe, en particulier sur l'espace d'administration. | Testé : 20 tentatives consécutives acceptées. |
| 4 | 🟠 | `lib/store.ts` | **Écritures non atomiques.** `fs.writeFileSync` direct : un arrêt brutal (conteneur tué, coupure de courant) laissait un JSON tronqué. | Analyse du code. |
| 5 | 🟠 | `app/checkout/succes/[ref]` | **Page de confirmation cassée.** `params.ref` lu sur une Promesse (Next 15+/16) → `undefined` → appel `/api/orders/undefined` → 404 → redirection systématique. | Erreur explicite dans les journaux Next : *« `params` is a Promise and must be unwrapped with `await` or `React.use()` »*. |
| 6 | 🟠 | `lib/orders.ts` | Références de commande **séquentielles et devinables**, et numérotation basée sur `liste.length` (doublons possibles après suppression). | `ORD-2026-00001`, `ORD-2026-00002`. |
| 7 | 🟠 | `lib/auth.ts` | **Déconnexion inefficace** : le cookie était effacé mais le jeton restait valide 30 jours. Un jeton volé restait utilisable. | Analyse du code. |
| 8 | 🟠 | `.env` / `lib/auth.ts` | **Mot de passe administrateur obligatoirement en clair** dans la configuration. Comparaison à temps constant mais **fuyant la longueur** du mot de passe. | Analyse du code. |
| 9 | 🟡 | `/api/covers/[slug]` | Slug non validé → chemin construit par concaténation. Bloqué par le routage Next, mais **sans défense propre**. | Testé : traversées renvoyaient 404 (contenues), aucune validation explicite. |
| 10 | 🟡 | `app/login/page.tsx` | **Redirection ouverte** : le test `next.indexOf("/")===0 && indexOf("//")!==0` laissait passer `"/\evil.com"`, normalisé en `//evil.com` par le navigateur. | Analyse du code (hameçonnage). |
| 11 | 🟡 | `/api/auth/register` | Mot de passe accepté dès 8 caractères, aucun contrôle de composition, aucun format d'e-mail vérifié. | Testé : `password:"12345678"` accepté. |
| 12 | 🟡 | `app/contact/actions.ts` | Aucune limitation, aucune borne de longueur → un automate pouvait écrire des mégaoctets dans `data/messages.json`. | Analyse du code. |
| 13 | 🟡 | Toutes les API | `req.json()` sans limite de taille → un corps de plusieurs gigaoctets était lu en mémoire (déni de service). | Analyse du code. |
| 14 | 🟡 | `lib/store.ts` | Fichier JSON illisible → `lireJson` renvoyait `[]` **en silence**, et l'écriture suivante écrasait définitivement les données. | Analyse du code (perte de données définitive). |
| 15 | 🟡 | `app/globals.css` | Correctifs d'accessibilité documentés dans `docs/AUDIT-UI-UX-SITE-PERSAN.md` **disparus** : aucun `:focus-visible`, aucun `prefers-reduced-motion`, et `.btn--gold` revenu à un contraste de **3,78:1** (sous le seuil WCAG 4,5:1). | Mesuré : zéro occurrence de `focus-visible` dans le CSS. |
| 16 | 🟡 | `app/blog/page.tsx` | Les **113 articles complets (4,5 Mo)** étaient sérialisés et envoyés au navigateur, alors que le catalogue n'affiche que titre/extrait/date. | Mesuré : réponse `/blog` = **4 733 347 octets**. |
| 17 | 🟡 | `lib/catalog.ts` | `lireJson` relisait et re-parsés `articles.json` (4,8 Mo) **à chaque requête**. | Mesuré : ~38 ms de `JSON.parse` par requête. |
| 18 | 🔵 | `app/api/cart/route.ts` | `console.log` de débogage laissés en production ; assertions de non-nullité `cartId!` masquant un type réellement optionnel. | Analyse du code. |
| 19 | 🔵 | `Dockerfile` | Conteneur exécuté en **root**, alors qu'il monte `data/` (comptes, achats) et `content/` (livres). | Analyse du code. |
| 20 | 🔵 | `lib/catalog.ts` | `require()` dynamique cassant le traçage des fichiers par Turbopack pour la sortie `standalone` Docker. | Analyse du code. |
| 21 | 🔵 | `app/api/cart`, `lib/cart.ts` | Types `string \| undefined` contournés par `!` au lieu d'être traités. | Révélé par `tsc` après retrait des `!`. |

---

## 3. Corrections de sécurité appliquées

### 3.1 🛡️ Durcissement de l'espace d'administration *(demande prioritaire)*

| Mesure | Détail |
|---|---|
| **Anti force brute renforcé** | Règle dédiée `admin-login` : **5 essais / 10 min**, puis **blocage 30 min**. Deux compteurs : par adresse IP **et par nom d'utilisateur seul** — un attaquant qui distribue ses requêtes sur plusieurs IP reste bloqué (la clé du second compteur n'inclut volontairement **pas** l'IP). |
| **Mot de passe hachable** | Nouvelle variable `ADMIN_PASSWORD_HASH` (scrypt, sel aléatoire), **prioritaire** sur `ADMIN_PASSWORD`. Le mot de passe n'est plus obligatoirement en clair. Génération : `npm run hash:admin "VotreMotDePasse"`. |
| **Comparaison à temps constant** | Les deux branches (utilisateur et mot de passe) sont **toujours** évaluées ; comparaison sur empreintes SHA-256 de longueur fixe → plus de fuite de longueur ni de timing. |
| **Révocation à la déconnexion** | `deconnexionAdmin` ajoute le jeton à la liste de révocation : une session admin volée cesse d'être valide après « sortie ». |
| **Journalisation** | Chaque échec et chaque blocage sont écrits dans les journaux (`[securite] …`), sans jamais enregistrer le mot de passe. |
| **Message d'erreur unique** | Identique pour « utilisateur inconnu » et « mot de passe faux ». |

### 3.2 🔐 Authentification et sessions

- **Déconnexion réellement efficace** : chaque jeton porte désormais un identifiant unique
  (`jti`). `revoquerJeton()` l'inscrit dans une liste persistante (`data/revoked.json`,
  purgée à l'expiration). Un jeton volé rejoué après logout est refusé.
- **Le jeton n'est plus exposé au JavaScript** : `/api/auth/login` et `/api/auth/register`
  renvoyaient le jeton dans le corps JSON en plus du cookie. Il ne transite plus que par le
  cookie `HttpOnly`.
- **Anti force brute sur la connexion utilisateur** : 8 essais / 10 min par IP **et**
  8 essais / 10 min par compte visé (clé sur l'e-mail seul), blocage 15 min, en-tête
  `Retry-After`.
- **Politique de mot de passe renforcée** : 10 caractères minimum (au lieu de 8), au moins
  une lettre et un chiffre, longueur maximale 200, et liste de mots de passe courants refusés.
- **Validation stricte des e-mails** (motif + longueur bornée à 254), sur l'inscription
  **et** sur le formulaire de contact.
- **Aucune élévation de privilège** : le rôle est imposé à `"student"` côté serveur, quelle
  que soit la valeur envoyée.
- **Secret faible refusé en production** : `AUTH_SECRET` contenant `CHANGE_ME`, `secret`,
  `test`… lève une erreur explicite au démarrage au lieu de signer les sessions avec un
  secret prévisible.

### 3.3 🚪 Contrôle d'accès

- **`/api/payment/callback` désormais authentifié** : session obligatoire **et** la commande
  doit appartenir à l'utilisateur connecté. Toute tentative non autorisée redirige vers
  `/checkout/echec` sans révéler l'existence de la commande.
- **Références de commande non devinables** : `ORD-2026-00002-A626` (suffixe aléatoire),
  numérotation dérivée du plus grand numéro existant (plus de doublon après suppression).
  Les anciennes références restent valides.
- **Cloisonnement vérifié** : une commande d'un autre utilisateur renvoie **404** (et non
  403), ce qui n'indique même pas qu'elle existe.
- **Actions serveur d'administration** : les 12 actions appellent `exigerAdmin()` ; contrôle
  confirmé par les tests.
- **Répertoire des couvertures** : liste blanche `^[a-z0-9-]{1,80}$` sur le slug **et**
  vérification que le chemin résolu reste sous `content/livres`.
- **Redirection ouverte corrigée** sur `/login?next=` : refus des barres obliques inverses,
  des `//` et des caractères de contrôle.

### 3.4 📦 Intégrité des données

- **Écriture atomique** : toutes les écritures passent par `ecrireJson()`, qui écrit dans un
  fichier temporaire puis le renomme (`rename` = atomique sur un même système de fichiers).
  Un lecteur ne voit jamais un fichier à moitié écrit.
- **Sauvegarde des fichiers corrompus** : un JSON illisible est copié dans `data/corrompus/`
  et signalé dans les journaux, au lieu d'être silencieusement remplacé par `[]` puis écrasé.
- **Opérations « lire → modifier → écrire » regroupées** dans `modifierJson()` avec garde
  anti-réentrance : panier, achats, commandes, comptes, messages, catalogue, distribution.
  *Test : 8 achats simultanés du même livre → **1 seul** enregistrement créé.*
- **Copie défensive** : chaque lecture renvoie un clone, donc une requête ne peut pas
  modifier les données vues par une autre.

### 3.5 🌐 En-têtes HTTP et surface d'attaque

- **CSP** de confinement : `default-src 'self'`, `object-src 'none'`, `frame-ancestors
  'none'`, `form-action 'self'`, `base-uri 'self'`.
- `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`,
  `Referrer-Policy: strict-origin-when-cross-origin`,
  `Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()`,
  `Cross-Origin-Opener-Policy: same-origin`.
- **HSTS** automatique dès que `NEXT_PUBLIC_SITE_URL` est en `https://` (jamais en http
  local, ce qui bloquerait le développement).
- **`X-Powered-By` masqué** (ne révèle plus Next.js).
- **Corps de requête borné à 64 Ko** (`413` au-delà) sur toutes les API.
- **`console.log` de débogage supprimés** de `/api/cart`.
- **Conteneur non-root** (`USER nodejs`, uid 10001) dans le `Dockerfile`.

> **Note honnête sur la CSP :** Next.js émet des scripts et des styles en ligne et le projet
> utilise massivement des styles inline ; `'unsafe-inline'` reste donc nécessaire pour ne pas
> casser l'affichage. Le passage à une CSP avec **nonce** (via un middleware) est la
> recommandation n°1 de la section « reste à faire ».

---

## 4. Corrections de programmation

| Fichier | Correction |
|---|---|
| `app/checkout/succes/[ref]/page.tsx` | **Bug majeur** : `params` est une Promesse → déplié avec `use()`. La page de confirmation s'affiche à nouveau. |
| `lib/catalog.ts` | `require()` dynamique remplacé par un import direct (traçage Turbopack pour Docker). |
| `lib/catalog.ts` | Garde-fous de type sur les lectures (`lireCours`, `lireLivres`, `lireTousArticles`) : plus d'entrée `null` propagée. |
| `lib/orders.ts` | `marquerPaye` rendu **idempotent** (rejouer un callback ne duplique rien). |
| `lib/purchase.ts` | Achats préfixés `ACH-` : ils ne peuvent plus être confondus avec les commandes `ORD-`. |
| `app/api/cart/route.ts` | Types `string \| undefined` traités correctement au lieu d'être forcés par `!`. |
| `app/api/checkout/route.ts` | Idem ; plus d'assertion hasardeuse sur `cartId`. |
| `lib/distribution.ts` | Écriture désormais centralisée (atomique + cache invalidé) ; imports inutilisés retirés. |
| `app/globals.css` | Restauration des correctifs d'accessibilité perdus (voir §5.3). |
| `app/faq/page.tsx` | Styles inline remplacés par la classe `.faq-item`. |
| `next.config.ts` | Correction d'un en-tête écrit `ReferrerPolicy` au lieu de `Referrer-Policy` (nom standard). |

---

## 5. Améliorations de performances

Mesures effectuées **en mode production** (`npm run build && npm start`), médiane sur 13
requêtes après échauffement.

### 5.1 Cache des données (équivalent du rôle qu'aurait Redis)

`lib/store.ts` met en cache les fichiers JSON parsés, avec invalidation sur la date de
modification du fichier (et vérification de fraîcheur toutes les 5 s par sécurité).
Gain isolé par comparaison A/B (`STORE_CACHE=0`) :

| Page | Sans cache | Avec cache | Gain |
|---|---|---|---|
| `/blog/why-cream-separates` | 109,6 ms | **20,5 ms** | **−81 %** |
| `/blog` | 169,2 ms | 137,8 ms | −19 % |
| `/` | 10,0 ms | 8,3 ms | −17 % |

### 5.2 Réduction du poids des pages

`/blog` transmettait les 113 articles **complets** (blocs de texte et images compris) au
composant client, alors que le catalogue n'affiche que des métadonnées. Ajout d'une
projection allégée (`lireArticlesResumes()`).

| | Avant | Après |
|---|---|---|
| Poids de la réponse `/blog` | **4 733 347 o (4,51 Mo)** | **223 107 o (218 Ko)** → **−95,3 %** |
| Temps de réponse `/blog` | 137,8 ms | **17,2 ms** → **−88 %** |

### 5.3 Résultat final (production)

| Page | Référence initiale (dev) | Après audit (prod) |
|---|---|---|
| `/` | 51,9 ms | **8,2 ms** |
| `/books` | 95,9 ms | **14,2 ms** |
| `/blog` | 216,3 ms | **17,2 ms** |
| `/courses` | 58,7 ms | **10,4 ms** |
| `/blog/[slug]` | 164,0 ms | **18,7 ms** |
| `/sitemap.xml` | 43,6 ms | **2,1 ms** |
| `/cart` | 32,9 ms | **1,6 ms** |

*Les deux colonnes ne sont pas strictement comparables (développement vs production) ; la
comparaison rigoureuse est donnée en §5.1 et §5.2.*

### 5.4 Autres optimisations

- `/sitemap.xml` n'utilise plus que les résumés d'articles (slug + date).
- `/blog/[slug]` : la liste des articles liés est lue **une** fois au lieu de deux.
- En-têtes `Cache-Control` adaptés : `private, no-store` sur toutes les réponses
  personnalisées (`/api/account`, `/api/orders`, session), `public, max-age=86400` sur les
  couvertures.
- `poweredByHeader: false` et `reactStrictMode: true`.

### 5.5 Accessibilité rétablie (correctifs perdus)

- Anneau **`:focus-visible`** global (2 px, décalage 2 px), avec variante claire sur fonds
  sombres — critère WCAG 2.4.7.
- Bloc **`prefers-reduced-motion`** : animations et transitions neutralisées — critère
  WCAG 2.3.3.
- **`.btn--gold` repassé à 6,60:1** (base) et 9,12:1 (survol), contre 3,78:1 précédemment —
  critère WCAG 1.4.3.
- Nouveaux tokens `--focus-ring`, `--brass-dd`, `--ease-out-quint`, `--ease-out-cubic`.
- Cible tactile des questions fréquentes portée à 44 px avec chevron animé.

---

## 6. Vérifications et tests exécutés

### 6.1 `npm run typecheck` — ✅ 0 erreur

### 6.2 `npm run build` — ✅ compilé, 47 pages générées

### 6.3 `npm run test:auth` — ✅ **29 / 29**

Tests unitaires de `lib/auth.ts` (compilation TypeScript à la volée, exécution dans un
répertoire temporaire pour ne pas toucher `data/`) : identifiants admin en clair **et**
haché, priorité du hash, falsification et expiration des jetons, révocation, isolement
entre jetons, format scrypt, refus des hachages non conformes.

### 6.4 `npm run test:security` — ✅ **36 / 36**

Suite HTTP automatisée (`scripts/tests-securite.mjs`), serveur lancé avec `TRUST_PROXY=1`
pour que chaque acteur dispose de sa propre adresse :

| Groupe | Résultat |
|---|---|
| En-têtes de protection | 7 / 7 — CSP, nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy, X-Powered-By masqué, cohérence HSTS |
| Anti force brute | 4 / 4 — **blocage après 8 essais** (`Retry-After 900 s`) ; **blocage maintenu malgré 8 IP différentes** ; messages d'erreur identiques ; jeton uniquement en cookie `HttpOnly` |
| Inscription | 4 / 4 — mot de passe court / sans chiffre / e-mail invalide refusés ; **rôle forcé à `student` malgré `role:"admin"` envoyé** |
| Contrôle d'accès | 10 / 10 — commande d'autrui **404**, sans session **401**, callback de paiement refusé **sans session** et **pour autrui**, téléchargement non acheté **403**, acheté **200** (1 895 Ko), sans session **403**, `/admin` redirigé |
| Validation des entrées | 4 / 4 — 3 traversées de répertoire bloquées (**400**), couverture valide **200**, corps 200 Ko → **413**, JSON invalide → **400** |
| Intégrité des données | 3 / 3 — **8 achats simultanés = 1 seul enregistrement**, jeton volé invalidé après logout (**200 → 401**), aucun fichier `.tmp` résiduel |
| Disponibilité | 3 / 3 — **17 pages publiques à 200**, 404 personnalisée, `/admin` exclu du robots.txt |

### 6.5 Contrôles manuels complémentaires

- **Parcours complet** (navigateur simulé) : inscription → ajout au panier → commande →
  référence générée `ORD-2026-00002-A626`.
- **Page de confirmation** : rendu serveur en **200** avec l'état de chargement, et **aucune**
  erreur `params is a Promise` dans les journaux (elle apparaissait systématiquement avant
  le correctif).
- **Script de hachage** : `npm run hash:admin` génère bien une valeur `scrypt$…` et refuse
  les mots de passe de moins de 12 caractères.
- **`npm audit`** : **0 vulnérabilité** connue dans les dépendances (61 paquets).

---

## 7. Points non corrigés et limites — à traiter

| # | Sujet | Raison / recommandation |
|---|---|---|
| 1 | **CSP sans nonce** | `'unsafe-inline'` reste nécessaire car Next.js génère des scripts/styles en ligne. Passer par un middleware qui injecte un nonce est la suite logique, mais c'est une modification d'architecture (à valider avec vous). |
| 2 | **Test navigateur non exécuté ici** | `npm run test:visual` (Puppeteer) est fourni et prêt, mais **Chrome n'a pas pu être téléchargé dans cet environnement** (accès réseau limité aux dépôts de paquets). La page de confirmation a donc été vérifiée par son rendu serveur + l'API, **pas** par un vrai clic. **À lancer localement.** |
| 3 | **Limitation de débit en mémoire** | Le limiteur vit dans le processus Node : un redémarrage le vide, et plusieurs instances ne le partagent pas. Recommandé : `TRUST_PROXY=1` derrière nginx + `limit_req` nginx. Sans `TRUST_PROXY`, tous les visiteurs partagent un compartiment (les limiteurs « par compte » prennent alors le relais). |
| 4 | **Cache en mémoire** | Même limite : si vous passez à plusieurs instances, mettre `STORE_CACHE=0` ou utiliser un stockage partagé. Le cache est invalidé par la date de modification du fichier, ce qui couvre les modifications faites via `/admin`. |
| 5 | **Pas de pagination serveur sur `/books`** | Les 55 livres sont rendus d'un coup. Acceptable à cette échelle ; une pagination deviendra utile au-delà de ~200. |
| 6 | **Images non optimisées** | `images: { unoptimized: true }` conservé. Activer le pipeline `next/image` demande `sharp` et remplace les balises `<img>` ; je ne l'ai pas fait pour ne pas modifier le rendu sans validation visuelle. |
| 7 | **Pas de tests de bout en bout** | Vitest/Playwright non ajoutés : l'installation de navigateurs est bloquée ici. Le squelette HTTP (`tests-securite.mjs`) est prêt et rejouable. |
| 8 | **Aucune vérification d'e-mail à l'inscription** | Aucun service d'envoi configuré dans le projet ; à décider. |
| 10 | **46 couleurs hexadécimales restent en dur** dans les composants | Chacune n'est utilisée qu'une ou deux fois, dans des illustrations ou dégradés décoratifs. Créer un token par teinte unique déplacerait la valeur sans gain de maintenabilité (skill `better-colors`). |
| 11 | **JSON-LD non ajouté à `/login`, `/register`, `/account`, `/admin/login`** | Volontaire : ces pages sont déjà en `noindex`, un balisage structuré n'y apporterait rien. |
| 9 | **Contenu dupliqué / livre en français** | 3 livres partagent la couverture d'un autre volume et `formulation-cosmetique` est rédigé en français sur un site persan. Signalé lors de l'examen initial, **non traité** : c'est une décision éditoriale, pas technique. |

---

## 8. Modifications enregistrées

**Phase 1 : 35 fichiers modifiés, 6 fichiers créés** (+1 335 / −316 lignes).
**Phase 2 (compétences) : ~30 fichiers modifiés, 2 créés** — voir la partie 2, section 10.

**Total de la PR #9 : 72 fichiers, +3 544 / −433 lignes.** Aucun fichier `.env`,
aucune donnée personnelle (`data/users.json`, `orders.json`…) n'a été versionné :
ces fichiers sont couverts par `.gitignore`. Le seul fichier d'environnement
modifié est `.env.example`, c'est-à-dire le **modèle** sans aucun secret.

### Nouveaux fichiers

| Fichier | Rôle |
|---|---|
| `lib/rate-limit.ts` | Limiteur de débit en mémoire, fenêtre glissante, blocage temporaire, nettoyage périodique |
| `lib/http.ts` | Lecture de corps JSON bornée (64 Ko), en-têtes `Cache-Control` privés, utilitaires de limitation |
| `scripts/tests-securite.mjs` | Suite de 36 tests HTTP (`npm run test:security`) |
| `scripts/tests-auth.mjs` | 29 tests unitaires de l'authentification (`npm run test:auth`) |
| `scripts/verification-visuelle.mjs` | Contrôle navigateur Puppeteer (`npm run test:visual`) — nécessite Chrome |
| `scripts/hasher-mot-de-passe-admin.mjs` | Générateur de `ADMIN_PASSWORD_HASH` (`npm run hash:admin`) |

### Principaux fichiers modifiés

`lib/auth.ts` · `lib/store.ts` · `lib/cart.ts` · `lib/orders.ts` · `lib/purchase.ts` ·
`lib/users.ts` · `lib/catalog.ts` · `lib/distribution.ts` · `next.config.ts` ·
`app/admin/actions.ts` · `app/checkout/succes/[ref]/page.tsx` · `app/login/page.tsx` ·
`app/contact/actions.ts` · `app/globals.css` · `app/faq/page.tsx` · `app/blog/page.tsx` ·
`app/blog/[slug]/page.tsx` · `app/sitemap.ts` · `components/BlogCatalog.tsx` ·
`Dockerfile` · `.env.example` · `.gitignore` · `package.json` · 11 routes API.

### Rien n'a été supprimé

Aucune page, aucune route, aucune fonctionnalité, aucune donnée. Les fichiers JSON
(`articles.json`, `books.json`, `courses.json`) sont **intacts** — seules les écritures
futures passent par le nouveau mécanisme atomique. Les catalogues restent compatibles :
les anciennes références de commande (`ORD-2026-00001`) continuent de fonctionner.

---

---

# PARTIE 2 — Audit conduit avec les paquets de compétences (`skills/`)

Le dépôt contient **20 paquets de compétences** (320 fichiers `SKILL.md`) : `claude-seo`,
`dompurify`, `helmet`, `nextjs`, `pro-max-design-system`, `pro-max-ui-ux-pro-max`,
`jakub-krehel` (8 sous-compétences), `taste-skill`, `design-motion-principles`,
`emil-kowalski-animate`, `eslint`, `prettier`, `marketing-skills`, `scientific-skills`,
`k-dense-scientific-writer`, `pro-max-banner-design`, `pro-max-brand`, `pro-max-design`,
`pro-max-slides`, `pro-max-ui-styling`.

Six d'entre eux ont produit des constats **vérifiables et corrigés**. Les autres décrivent
des méthodes de travail (rédaction, mise en page, motion) sans défaut mesurable sur ce
projet — je ne les ai pas invoqués pour gonfler le rapport.

## 10.1 🔴 `dompurify` — XSS persistante dans l'injection JSON-LD

**Constat.** `components/JsonLd.tsx` injectait le résultat de `JSON.stringify(data)` **tel
quel** dans un élément `<script type="application/ld+json">`. Les données proviennent de
`data/books.json` et `data/articles.json`, **éditables depuis l'administration** : un titre
contenant `</script><script>alert(document.cookie)</script>` fermait la balise
prématurément et faisait exécuter du JavaScript chez **tous les visiteurs** de la page.

Le skill `dompurify` est explicite : *« ne jamais introduire `dangerouslySetInnerHTML` sans
le nettoyer »* — or ce fichier en contenait un.

**Correction.** Nouvelle fonction `jsonSur()` dans `lib/seo.ts` : elle échappe `<`, `>`,
`&` (et les séparateurs de ligne U+2028/U+2029) en séquences `\u003c`, `\u003e`, `\u0026`.
Ces séquences sont **valides en JSON** : le moteur de recherche les décode et retrouve le
caractère d'origine, mais la réponse HTTP ne contient plus aucun `<` littéral.

**Vérification** — 7 tests, dont un qui rejoue la charge utile réelle :

```
[6] Sérialisation JSON-LD (échappement anti-XSS)
  ✔ aucun '<' littéral dans la sortie
  ✔ aucun '>' littéral dans la sortie
  ✔ la chaîne '</script>' est neutralisée  — échappée en \u003c/script\u003e
  ✔ le JSON reste valide après échappement  — JSON.parse() restitue le texte d'origine
  ✔ les séparateurs de ligne U+2028/U+2029 sont échappés
  ✔ cas réel : un titre d'article malveillant ne rompt pas la balise
```

S'y ajoute un contrôle **au niveau HTTP** sur 6 pages réellement servies
(`, /blog/why-cream-separates`, `/books/aloe-vera-fa`, `/books`, `/courses`, `/blog`) :
extraction de chaque bloc `ld+json`, absence de `<` et `>` littéraux, et `JSON.parse()`
réussi.

## 10.2 🛡️ `helmet` — alignement de `Referrer-Policy`

Le skill prescrit `Referrer-Policy: no-referrer` (valeur par défaut de Helmet). La valeur
re tenue en partie 1 était `strict-origin-when-cross-origin`. Le site n'utilisant aucune
analyse d'audience externe, la valeur du skill est la plus protectrice : **alignement
effectué** dans `next.config.ts`.

## 10.3 ⚙️ `nextjs` — conformité auditée point par point

| Règle du skill | État | Détail |
|---|---|---|
| `params` / `searchParams` asynchrones | ✅ | Le défaut de `app/checkout/succes/[ref]` a été corrigé en partie 1 |
| Aucun secret dans un Client Component | ✅ | vérifié : 0 variable non-`NEXT_PUBLIC` référencée dans un `.tsx` |
| Aucun import serveur (`fs`, `crypto`, `lib/auth`) dans un `"use client"` | ✅ | vérifié : 0 occurrence |
| Liens internes via `next/link` | ❌ → ✅ | **3 liens internes en `<a href="/…">`** contournaient le routeur (rechargement complet de page) → remplacés |
| `metadata` / `generateMetadata` (pas de `<title>` manuel) | ✅ | 0 balise `<title>` écrite à la main |
| `images.unoptimized` + `alt` pertinent | ✅ | 0 image sans `alt` (rapport SEO) |

## 10.4 🔍 `claude-seo` — 162 pages en défaut, ramenées à 0

Le dépôt fournit `scripts/seo-audit.mjs` (skill `claude-seo`) : 212 pages analysées.

| Indicateur | Avant | Après |
|---|---|---|
| Pages avec un problème SEO | **162** | **0** |
| Meta description > 170 caractères | 162 (jusqu'à **556**) | 0 |
| `<title>` > 70 caractères | ~160 (jusqu'à **170**) | 0 |
| Pages sans JSON-LD | 9 (sur le sitemap) | 0 |
| Liens internes morts | 0 | 0 |
| Images sans `alt` | 0 | 0 |

**Corrections :**
- Nouveaux helpers dans `lib/seo.ts` : `tronquer()`, `titreSeo()`, `titreSeoMarque()`,
  `descriptionSeo()` (65 caractères pour le titre, 160 pour la description, coupure
  **sur un espace** pour ne pas tronquer un mot, normalisation des sauts de ligne qui
  gonflaient artificiellement la longueur). Appliqués sur `/blog/[slug]`, `/books/[slug]`,
  `/courses/[slug]`.
- JSON-LD ajouté aux 9 pages qui en étaient dépourvues : `/courses` et `/books`
  (`CollectionPage` + `ItemList`), `/blog` (`Blog` + 20 derniers articles), `/about`
  (`AboutPage`), `/contact` (`ContactPage`), `/distance-learning` et `/in-person`
  (`Course`), `/privacy` et `/terms` (`WebPage`).
- **`noindex` ajouté sur `/cart` et `/checkout/*`** : ces pages sont privées ou
  transactionnelles et étaient indexables (`index, follow`). Les métadonnées ne pouvant
  pas être exportées depuis un composant client, deux layouts serveurs ont été créés
  (`app/cart/layout.tsx`, `app/checkout/layout.tsx`), selon le motif déjà employé pour
  `/login`.

## 10.5 🎨 `pro-max-design-system` + `jakub-krehel/better-colors` — 111 couleurs en dur

**Constat.** 157 valeurs hexadécimales littérales étaient écrites **dans les composants**
(`.tsx`), ce qui interdit de réorienter le thème sans reprendre chaque fichier. Le skill
`better-colors` est catégorique : *« les primitives nomment une valeur, les tokens
sémantiques nomment un rôle… si un rôle n'a pas de token, ajoutez le token »*.

**Correction.** 12 tokens sémantiques ajoutés dans `:root` (`--espresso`, `--mint`,
`--mint-l`, `--sage`, `--sage-l`, `--sand-l`, `--sand-m`, `--blush-l`, `--orchid-l`,
`--mist`, `--pine-dd`) et **111 valeurs littérales remplacées** par des `var(--…)` dans
21 composants, dont 57 qui correspondaient déjà exactement à un token existant
(`#fff` → `var(--white)`, `#a67c34` → `var(--brass)`, `#f6ebd6` → `var(--brass-l)`).

**Vérification.** La feuille de style compilée définit bien les 12 nouveaux tokens, et le
HTML rendu contient les `var(--…)` attendus (40 occurrences de `var(--sage)`, 29 de
`var(--white)`…). Aucune régression visuelle : les valeurs remplacées sont **identiques**
à l'octet près.

**Restent 46 valeurs littérales**, chacune utilisée **une ou deux fois** dans des
illustrations ou des dégradés décoratifs. Le skill dit : *« ne générez pas un palier
qu'aucun rôle ne consomme »* — créer un token pour une teinte unique déplacerait la valeur
sans gagner en maintenabilité. Choix assumé et signalé.

## 10.6 Compétences consultées sans défaut mesurable

`eslint` (aucune règle à enfreindre : le projet n'a pas de configuration ESLint à corriger
et `tsc` passe), `prettier` (mise en forme homogène), `taste-skill`,
`design-motion-principles`, `emil-kowalski-animate` (les courbes `--ease-out-quint` et
`--ease-out-cubic` déjà en place satisfont les principes énoncés), `marketing-skills`,
`scientific-skills`, `k-dense-scientific-writer`, `pro-max-*` (banner, brand, design,
slides, ui-styling, ui-ux-pro-max). Leur contenu porte sur la **création** de contenu et
d'interfaces, pas sur l'audit d'un existant : je ne les ai pas mobilisés pour produire des
constats de complaisance.

## 10.7 Bilan des tests après la partie 2

| Vérification | Résultat |
|---|---|
| `npm run typecheck` | ✅ 0 erreur |
| `npm run build` | ✅ succès |
| `npm run test:security` | ✅ **37 / 37** (36 de la partie 1 + le contrôle JSON-LD) |
| `npm run test:auth` (tests unitaires) | ✅ **41 / 41** (29 de la partie 1 + 6 XSS + 6 troncature SEO) |
| `npm run seo:audit` | ✅ **0 page en défaut** (162 avant) |
| `npm audit` | ✅ 0 vulnérabilité |
| Contrôle du rendu | ✅ les 12 nouveaux tokens sont présents dans le CSS compilé |

**Performances après la partie 2** (production, médiane sur 13 requêtes) :
`/` 12,7 ms · `/books` 13,2 ms · `/blog` 18,1 ms · `/courses` 11,2 ms ·
`/blog/why-cream-separates` 21,5 ms · `/sitemap.xml` 1,7 ms · `/faq` 5,8 ms · `/cart` 1,5 ms.
Les ajouts de JSON-LD coûtent environ 2 ms et 30 Ko par page de catalogue ; le gain net
reste celui de la partie 1 (`/blog` : 4,51 Mo → **246 Ko**, soit **−95 %**).

---

## 9. Actions à effectuer de votre côté

1. **Hacher le mot de passe administrateur** (recommandé) :
   ```powershell
   npm run hash:admin "VotreNouveauMotDePasse"
   ```
   Coller la ligne `ADMIN_PASSWORD_HASH=…` obtenue dans `.env`.
2. **Derrière un reverse-proxy** : ajouter `TRUST_PROXY=1` dans `.env` pour que
   l'anti-force-brute utilise la vraie adresse IP des visiteurs.
3. **En HTTPS** : renseigner `NEXT_PUBLIC_SITE_URL=https://votre-domaine` → HSTS activé
   automatiquement.
4. **Vérifier visuellement** : `npm run test:visual` (Chrome requis) puis
   `npm run test:security` après redémarrage.
