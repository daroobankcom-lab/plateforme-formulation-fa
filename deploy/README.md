# deploy/ — environnements staging & production

| Fichier | Rôle |
|---|---|
| `docker-compose.staging.yml` | Prévisualisation en ligne, port hôte **3100**, volumes dédiés, `restart unless-stopped` |
| `docker-compose.production.yml` | Production, port 3000, `restart always`, journaux bornés |
| `env/staging.env.example` | Modèle de variables staging (sans secret réel) |

Le `docker-compose.yml` à la racine reste **inchangé** : c'est votre
environnement de développement local.

Workflows GitHub associés :
- `.github/workflows/ci.yml` — à chaque push/PR : typecheck, tests (41), build
- `.github/workflows/deploy-staging.yml` — après push sur `main` : déploiement SSH du staging ( chemin « VPS nu », optionnel si Coolify gère l'auto-déploiement)
- `.github/workflows/deploy-production.yml` — déploiement production **manuel uniquement**

Guides : `docs/guide-staging-coolify.md` puis `docs/guide-deploiement-production.md`.
Audit et comparatif : `docs/audit-technique.md`, `docs/comparatif-hebergement.md`.
