# Guide — Mise en production, sauvegardes et migration serveur

> Prérequis : staging opérationnel (voir `guide-staging-coolify.md`).
> Règle d'or : **la production ne reçoit jamais rien automatiquement**.

## 1. Mise en production (première fois)

### Option A — Coolify (recommandée, même serveur que le staging)

1. Coolify → nouveau projet `zibology-production` → application Dockerfile
   du dépôt, branche `main`.
2. Domaine : `https://zibology.ir` (+ rediriger `www` → apex).
3. Volumes persistants **distincts du staging** :
   - hôte `/data/zibology-prod/data` → conteneur `/app/data`
   - hôte `/data/zibology-prod/content` → conteneur `/app/content`
4. Variables d'environnement :

```env
AUTH_SECRET=<NOUVEAU secret 48+ caractères, différent du staging>
ADMIN_USER=admin
ADMIN_PASSWORD_HASH=<scrypt — générer : npm run hash:admin "mot de passe">
NEXT_PUBLIC_SITE_URL=https://zibology.ir
TRUST_PROXY=1
SMS_MODE=live
MELLI_USERNAME=...
MELLI_PASSWORD=...
MELLI_FROM=50004001280301
PAYMENT_MODE=demo   # jusqu'à implémentation de Zarinpal/IDPay
```

5. **Auto-deploy : désactivé.** On déploie avec le bouton *Deploy* après
   validation sur le staging.
6. DNS : `zibology.ir` → IP du serveur. Vérifier `https://zibology.ir/robots.txt`
   et `https://zibology.ir/sitemap.xml` (adresses absolues attendues).

### Option B — VPS nu + Docker Compose

```bash
git clone https://github.com/daroobankcom-lab/plateforme-formulation-fa.git /srv/zibology
cd /srv/zibology
cp .env.example .env && nano .env          # renseigner les valeurs prod
docker compose -f deploy/docker-compose.production.yml up -d --build
```

Mises à jour ultérieures : soit via le workflow GitHub
`deploy-production.yml` (bouton *Run workflow*, voir §3), soit à la main :

```bash
cd /srv/zibology && git pull && docker compose -f deploy/docker-compose.production.yml up -d --build
```

## 2. Vérifications post-déploiement

- [ ] `https://zibology.ir` charge, logo زیبولوژی présent
- [ ] Inscription OTP (SMS réel reçu)
- [ ] Connexion admin + déconnexion
- [ ] Téléchargement d'un dossier pédagogique après OTP
- [ ] `docker compose -f deploy/docker-compose.production.yml ps` → `healthy`
- [ ] Volumes : `ls /data/zibology-prod/data` (users.json apparaît après 1 inscription)

## 3. Déploiement via GitHub Actions (option B)

Le workflow `.github/workflows/deploy-production.yml` se déclenche
**uniquement à la main** (onglet Actions → *Deploy production* → *Run
workflow*). Prérequis (une seule fois) :

1. Générer une clé SSH dédiée : `ssh-keygen -t ed25519 -f deploy_key` (sans
   passphrase). Clé publique → `~/.ssh/authorized_keys` du serveur.
2. Dans GitHub → Settings → Secrets and variables → Actions → *Secrets* :
   - `PRODUCTION_HOST` = IP du serveur
   - `PRODUCTION_USER` = utilisateur SSH
   - `PRODUCTION_SSH_KEY` = contenu privé de `deploy_key`
3. Dans *Variables* du dépôt : `PRODUCTION_ENABLED = true` (garde-fou : le
   workflow reste neutre tant que la variable n'existe pas).

Le workflow `deploy-staging.yml` fonctionne pareil avec `STAGING_*`
(utilisé seulement si l'on n'utilise pas Coolify pour le staging).

## 4. Sauvegardes

```bash
# Sauvegarde manuelle complète (data + contenu)
tar -czf zibology-backup-$(date +%F).tar.gz -C /data/zibology-prod .

# Restauration
tar -xzf zibology-backup-2026-11-12.tar.gz -C /data/zibology-prod
docker - compose … restart   # ou bouton Restart dans Coolify
```

Le cron quotidien est décrit dans le guide staging. **Télécharger
régulièrement une copie hors serveur** (FTP/OneDrive) : c'est la seule
source des comptes et achats — git ne les contient pas.

## 5. Migration vers un autre serveur (portabilité)

L'architecture a été pensée pour ça : **tout le code est dans git, toutes les
données sont dans deux dossiers**.

```bash
# --- Sur le NOUVEAU serveur ---
# 1. Docker + miroir (Iran) + Coolify  (cf. guide staging, étapes 2-3)
# 2. Récupérer le projet : git clone … ou rebrancher Coolify à GitHub

# --- Sur l'ANCIEN serveur (pendant une fenêtre de maintenance) ---
# 3. Arrêter les écritures et archiver
docker stop <conteneur prod>
tar -czf /tmp/zibology-data.tar.gz -C /data/zibology-prod .

# 4. Transférer
scp /tmp/zibology-data.tar.gz root@<NOUVEAU_SERVEUR>:/tmp/

# --- Sur le NOUVEAU serveur ---
# 5. Restaurer dans les volumes vides
mkdir -p /data/zibology-prod && tar -xzf /tmp/zibology-data.tar.gz -C /data/zibology-prod
# 6. Renseigner le .env (mêmes secrets ou nouveaux)
# 7. Déployer (Coolify : bouton Deploy / nu : compose up -d --build)
# 8. Vérifier (§2), puis basculer le DNS zibology.ir vers la nouvelle IP
```

Basculer le DNS **en dernier**, après vérification complète. L'ancien serveur
peut rester en secours quelques jours.

## 6. Montée en charge (si un jour nécessaire)

Le projet est mono-processus par environnement (rate-limit et cache en
mémoire). Tant que le trafic reste celui d'un site de formation (même
centaines de visiteurs simultanés), un CX22 suffit largement. Au-delà :
passer le rate-limit au reverse-proxy (nginx `limit_req` ou Traefik), puis
envisager 2 répliques derrière un load-balancer — décision à prendre avec
des métriques réelles, pas par anticipation.
