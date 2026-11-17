# Audit technique — Plateforme Zibology (novembre 2026)

> Audit réalisé par lecture directe du dépôt (`main` @ `fa1c3e9`), sans exécution.
> Objectif : établir l'architecture réelle avant tout choix d'hébergement.

## 1. Vue d'ensemble

**Un monolithe full-stack Next.js unique.** Le frontend et le backend vivent dans
la même application, le même processus Node, le même conteneur Docker. Il n'y a
**ni base de données SQL/NoSQL externe, ni Redis, ni worker, ni file d'attente** :
la persistance repose sur des fichiers JSON sur disque, montés en volumes Docker.

Conséquence directe pour l'hébergement : **un seul service à exécuter**, avec
deux volumes persistants (`data/` et `content/`). Aucune orchestration complexe
n'est nécessaire.

## 2. Frontend

| Élément | Détail |
|---|---|
| Framework | **Next.js 16.4** (App Router, React Server Components) |
| UI | **React 19.2.8** / react-dom 19.2.8 |
| Langue / direction | Persan (`lang="fa" dir="rtl"`), RTL natif |
| Styles | CSS maison (`app/globals.css`, design system v2 « آتلیهٔ آزمایشگاهی »), aucune lib CSS |
| Polices | **Vazirmatn** via `@fontsource/vazirmatn` → fichiers woff2 auto-hébergés, zéro CDN externe |
| Images | `images: { unoptimized: true }` — pas de service d'optimisation externe |
| Pages | ~25 routes (accueil, catalogues cours en ligne/vidéo/présentiel, livres, blog, panier, checkout, compte, admin, pages légales) |

## 3. Backend

| Élément | Détail |
|---|---|
| Runtime | Node.js 22 (image Docker `node:22-alpine`), sortie **standalone** |
| API | **17 route handlers** (`app/api/**/route.ts`) : auth (login/logout/me/register), OTP (send/verify), cart, checkout, payment/callback, orders, purchase, progress, account, books/download, free/download, covers |
| Server Actions | 2 (`app/admin/actions.ts`, `app/contact/actions.ts`) |
| Communication front↔back | **Même origine** : composants serveur + appels fetch relatifs vers `/api/*` ; aucun CORS, aucune URL absolue interne |

## 4. Langages et outillage

- **TypeScript** strict (application + `next.config.ts`)
- **JavaScript ESM** (`.mjs`) pour 32 scripts d'exploitation (générateurs PDF, tests, imports, audits)
- **Python** (scripts d'indexation auxiliaires), **Bash** (`docker/entrypoint.sh`), **PowerShell** (helpers Windows)
- Aucun framework de test externe : tests maison Node (`tests-auth.mjs` 41 tests, `tests-securite.mjs`, `verification-visuelle.mjs` via Puppeteer 25 en devDependency)

## 5. Dépendances (remarquable)

**Quatre dépendances runtime au total** : `next`, `react`, `react-dom`,
`@fontsource/vazirmatn`. Zéro ORM, zéro lib d'auth, zéro client HTTP, zéro SDK.
Auth, rate-limit, persistance et paiement sont écrits maison — avantage décisif
pour la portabilité (aucune dépendance à un service managé).

## 6. Persistance des données (« base de données »)

- **Fichiers JSON** dans `data/`, lus/écrits par `lib/store.ts` :
  - **écriture atomique** (temporaire + rename), cache mémoire invalidé par mtime, copie défensive, isolation des fichiers corrompus dans `data/corrompus/`.
- Catalogues versionnés git : `articles.json` (113 articles), `books.json`, `courses.json`, `cours-contenu.json`, `cours-lecons.json`, `faq.json`, `ressources-gratuites.json`.
- Données runtime **gitignorées** (utilisateurs, achats, paniers, commandes, progression, OTP, jetons révoqués…) → elles n'existent que dans les **volumes Docker**.
- Contenu téléchargeable : `content/` (PDF des 51 dossiers pédagogiques + 52 livres, ~227 Mo).
- **Amorçage** : `docker/entrypoint.sh` copie `data-seed`/`content-seed` depuis l'image au premier démarrage si les volumes sont vides, puis synchronise les nouveaux PDF.

## 7. Cache

- Cache **en mémoire du processus** (catalogues JSON par mtime). Pas de Redis.
- `lib/rate-limit.ts` : limiteur de débit **en mémoire** (anti force-brute login/admin, inscription, contact, achat). Valable pour **un seul processus** — parfait pour 1 conteneur, à compléter (nginx/Traefik) si montée en charge multi-instances.

## 8. Services externes

| Service | Usage | Activation |
|---|---|---|
| **Melli Payamak** (`rest.payamak-panel.com` + SOAP) | SMS OTP inscription/téléchargements gratuits, synchronisation contacts | `SMS_MODE=live` + identifiants `MELLI_*` |
| **Bunny Stream / Videa** | lecteurs vidéo iframe des cours (hosts re-validés, CSP dédiée) | liens stockés dans les données |
| **OmniRoute** (service IA de l'utilisateur) | assistance éditoriale admin | `OMNIROUTE_BASE_URL` (local à l'utilisateur) |
| 9 plateformes de publication (Telegram, HubSpot, WordPress, LinkedIn, Mastodon, Bluesky, DevTo, Discord, Slack) | diffusion d'articles depuis l'admin | variables dédiées, toutes **optionnelles** |

## 9. Authentification & sécurité (maison, auditée 2026-10)

- Jetons signés **HMAC** + mots de passe **scrypt**, `jti` + liste de révocation persistante (`data/revoked.json`).
- `AUTH_SECRET` < 32 caractères ou valeur d'exemple → **refus au démarrage en production** (fail-fast).
- Admin protégé (`app/admin/(protected)/` : users, orders, books, videos, messages, phones, distribution).
- En-têtes de sécurité globaux dans `next.config.ts` : CSP stricte, X-Frame-Options, HSTS (si HTTPS), etc.
- **~130 redirections 308 SEO générées au build** depuis `data/*.json` (les fichiers de données doivent donc être présents lors du build — c'est le cas, ils sont versionnés).

## 10. Paiement

Couche d'abstraction (`lib/payment.ts`) : `PAYMENT_MODE=demo` (confirmation
immédiate, **seul mode opérationnel**) ; Zarinpal/IDPay prévus par variables
mais **non implémentés**. Le staging en ligne peut donc tester tout le
parcours d'achat sans argent réel.

## 11. Configuration & variables d'environnement

Fichier référence : `.env.example` (aucun secret réel versionné).

| Variable | Rôle | Note déploiement |
|---|---|---|
| `AUTH_SECRET` | signature des sessions | **obligatoire, ≥ 32 car.**, fail-fast en prod |
| `ADMIN_USER` / `ADMIN_PASSWORD_HASH` | compte admin | préférer le hash scrypt (`npm run hash:admin`) |
| `NEXT_PUBLIC_SITE_URL` | URL publique (SEO, OG, sitemap, HSTS) | `https://zibology.ir` en prod, `https://staging…` en préversion |
| `TRUST_PROXY` | lire l'IP réelle derrière un reverse-proxy | **mettre `1` derrière Traefik/Coolify/nginx** |
| `SMS_MODE` | `dev` (OTP journalisé) / `live` | `dev` en staging |
| `PAYMENT_MODE` | `demo` / passerelle | `demo` partout pour l'instant |
| `MELLI_*`, `OMNIROUTE_*`, réseaux sociaux | services externes | tous optionnels |

## 12. Docker (existant, sain)

- `Dockerfile` multi-stage : deps → build (`DOCKER_BUILD=1` → standalone) → run (alpine, **utilisateur non-root 10001**, seuls standalone/static/public/data-seed/content-seed copiés).
- `docker-compose.yml` : 1 service `web`, ports 3000:3000, `env_file .env`, volumes `./data` et `./content`.
- `.dockerignore` : `.git`, `.env*`, `node_modules`, données personnelles (à compléter — voir §14).
- Contexte de build : **~463 Mo** (essentiellement `content/` + `public/`) — normal, comptez 20-60 s de transfert selon machine.

## 13. CI existante

`.github/workflows/generate-pdfs.yml` : régénère les PDF des livres et commite
(déclenchement manuel ou sur changement `content/livres/**/livre.html`).

## 14. Points d'attention pour le déploiement en ligne

1. **Volumes persistants obligatoires** (`data/`, `content/`) — sans eux, chaque redéploiement perd comptes/achats. Tout hébergeur retenu doit les supporter (VPS : natif ; Coolify/Dokploy : stockage persistant ; Railway/Render : volumes payants ; Vercel : **non supporté** → écarté d'office).
2. **`AUTH_SECRET` fail-fast** : générer un secret fort avant le premier démarrage prod.
3. **`TRUST_PROXY=1`** derrière le reverse-proxy HTTPS, sinon le rate-limit lit l'IP du proxy.
4. **Docker Hub inaccessible depuis l'Iran** (constaté sur le poste de l'utilisateur) : configurer le miroir `docker.arvancloud.ir` dans `/etc/docker/daemon.json` sur le serveur, **avant** le premier build.
5. `.dockerignore` incomplet : `data/progress.json`, `data/course-videos.json`, `data/cours-lecons.local.json`, `data/revoked.json`, `data/corrompus/`, `data/otp*.json` et `docs/` entrent encore dans l'image → à exclure (fait dans ce dépôt, voir PR).
6. **Pas de route `/api/health`** : le healthcheck Docker doit interroger `/` (fonctionne, mais une route dédiée légère serait plus propre — amélioration optionnelle).
7. **Redirections au build** : `next.config.ts` lit `data/*.json` — toute plateforme qui construit depuis le dépôt git fonctionne telle quelle.
8. Mono-processus assumé (rate-limit et cache mémoire) : parfait pour 1 conteneur par environnement.

## 15. Ressources nécessaires (estimation)

| Ressource | Minimum | Confort |
|---|---|---|
| CPU | 1 vCPU | 2 vCPU (build plus rapide) |
| RAM | 1 Go | 2-4 Go (build Next.js) |
| Disque | 10 Go | 20 Go (images + données + PDF) |
| Réseau | — | 20 To/mois inclus chez Hetzner ; largement suffisant |

Un VPS d'entrée de gamme (type Hetzner CX22 : 2 vCPU / 4 Go) fait tourner
**staging + production simultanément** avec marge.
