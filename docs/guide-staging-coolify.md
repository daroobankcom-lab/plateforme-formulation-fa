# Guide — Environnement de staging en ligne avec Coolify

> Objectif : un serveur en ligne où **chaque push GitHub sur `main` est
> automatiquement déployé et visible dans le navigateur**, sans toucher à la
> production. Durée : ~45 minutes la première fois.

## Étape 0 — Choisir et louer le serveur

| Option | Quand | Référence |
|---|---|---|
| Hetzner CX22 (2 vCPU / 4 Go / 40 Go NVMe) | paiement international possible | ~€8.39/mois (2026) |
| VPS Arvan Cloud / ParsPack équivalent | paiement en tomans | — |

Système : **Ubuntu 24.04 LTS** (ou Debian 12). Notez l'IP publique du serveur.

## Étape 1 — DNS

Chez votre registrar (zone `zibology.ir`) :

```
staging.zibology.ir.    A    <IP_DU_SERVEUR>
```

(prévoir aussi `zibology.ir` et `www` → même IP pour l'étape production.)

## Étape 2 — Préparer le serveur (SSH)

```bash
ssh root@<IP_DU_SERVEUR>

# Mises à jour + Docker officiel
apt update && apt -y upgrade
curl -fsSL https://get.docker.com | sh

# ⚠️ IRAN — Docker Hub est bloqué : configurer le miroir AVANT tout build
mkdir -p /etc/docker
cat > /etc/docker/daemon.json <<'EOF'
{ "registry-mirrors": ["https://docker.arvancloud.ir"] }
EOF
systemctl restart docker

# Vérifier : doit afficher le miroir
docker info | grep -A2 -i mirror

# Pare-feu : SSH + HTTP + HTTPS uniquement
ufw allow OpenSSH && ufw allow 80/tcp && ufw allow 443/tcp && ufw --force enable
```

## Étape 3 — Installer Coolify

```bash
curl -fsSL https://cdn.coollabs.io/coolify/install.sh | bash
```

L'installateur affiche l'URL d'administration (`http://<IP>:8000`) et vous
guide pour créer le compte administrateur. **Activez ensuite HTTPS pour
l'interface Coolify** (dans ses réglages, une fois le domaine configuré).

## Étape 4 — Connecter GitHub

Dans Coolify : **Sources** → *Add* → GitHub → *Public Repository* (simple) ou
*Private Repository* (crée une GitHub App en 2 clics, suivant les instructions
affichées — Coolify génère l'URL de callback automatiquement).

## Étape 5 — Créer le projet « staging »

1. **Projects** → *Add* → nom : `zibology-staging`.
2. *Add Resource* → *Dockerfile based* → sélectionner le dépôt
   `daroobankcom-lab/plateforme-formulation-fa`, branche **`main`**.
3. Configuration de l'application :
   - **Dockerfile location** : `/Dockerfile` (celui du dépôt, tel quel)
   - **Port** : `3000` (port exposé par le conteneur)
   - **Domain** : `https://staging.zibology.ir` (Coolify/Traefik génère le
     certificat Let's Encrypt automatiquement)
4. **Persistent storage** (⚠️ obligatoire, sinon perte de données à chaque déploiement) :
   - *Add storage* → type *Directory* (bind mount) → chemin conteneur **`/app/data`**
   - *Add storage* → type *Directory* → chemin conteneur **`/app/content`**
5. **Environment variables** (onglet dédié) — partir de
   `deploy/env/staging.env.example` :

```env
AUTH_SECRET=<générer 48+ caractères aléatoires>
ADMIN_USER=admin
ADMIN_PASSWORD=<mot de passe staging>
NEXT_PUBLIC_SITE_URL=https://staging.zibology.ir
TRUST_PROXY=1
SMS_MODE=dev
PAYMENT_MODE=demo
```

   `TRUST_PROXY=1` est indispensable : le site est derrière le reverse-proxy
   Traefik de Coolify (l'anti force-brute doit lire la vraie IP cliente).

6. **Deploy**. Premier build : 5-15 minutes (npm install + build Next.js).

## Étape 6 — Vérifier

- `https://staging.zibology.ir` → le site complet fonctionne (navigation,
  inscription OTP — codes visibles dans **Logs**, panier, checkout en mode
  démo, admin).
- Poussez un commit sur `main` → Coolify redéploie automatiquement (webhook),
  ~3-5 minutes plus tard la modification est en ligne.
- Chaque **pull request** peut obtenir sa propre URL de prévisualisation
  (réglage *Preview Deployments* de l'application) — idéale pour valider avant
  fusion.

## Étape 7 — Production (volontaire, jamais automatique)

Sur le même serveur : nouveau projet `zibology-production`, même dépôt, même
Dockerfile, **mais** :
- domaine `zibology.ir`
- volumes **distincts** (ex. `/data/zibology-prod/data` → `/app/data`)
- ses propres variables (voir `docs/guide-deploiement-production.md`)
- l'option *auto-deploy on push* **désactivée** : on déploie par le bouton
  *Deploy* de Coolify (ou par le workflow GitHub `deploy-production.yml`),
  uniquement quand une version est validée sur le staging.

## Sauvegardes (à faire dès la mise en prod)

```bash
# Sur le serveur — sauvegarde quotidienne des volumes (cron)
crontab -e
# 03:15 chaque nuit : archive data + content, garder 14 jours
15 3 * * * tar -czf /root/backups/zibology-$(date +\%F).tar.gz -C /data/zibology-prod . && find /root/backups -mtime +14 -delete
```

## Dépannage rapide

| Symptôme | Cause probable | Correctif |
|---|---|---|
| Build bloqué sur `node:22-alpine` | miroir Docker non configuré | §Étape 2 (`daemon.json`) puis relancer |
| Le site boucle sur erreur 500 au démarrage | `AUTH_SECRET` faible/absent | générer 48+ caractères (fail-fast volontaire) |
| Rate-limit bloque tout le monde | `TRUST_PROXY` absent derrière Traefik | ajouter `TRUST_PROXY=1` |
| Les données disparaissent au déploiement | volumes non montés | §Étape 5.4 |
| HTTPS en erreur | DNS pas propagé | attendre, puis *Redeploy* |
