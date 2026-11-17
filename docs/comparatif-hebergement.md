# Comparatif des solutions d'hébergement cloud — Zibology (novembre 2026)

> Dérivé de `docs/audit-technique.md` : le projet est **un conteneur unique**
> (monolithe Next.js) avec **deux volumes persistants** (`data/`, `content/`),
> zéro base externe, zéro Redis. Le besoin n'est donc pas « une usine
> d'orchestration » mais : un serveur Docker en ligne + auto-déploiement GitHub
> + préviews isolées de la production.

## 1. Critères dérivés du projet réel

1. Exécuter **un** service (le conteneur `web` du `docker-compose.yml`).
2. Volumes persistants **obligatoires** (sinon perte des comptes/achats à chaque déploiement).
3. Déploiement automatique sur push GitHub (branche `main` → staging).
4. Environnements **séparés** : dev (local, déjà en place) / staging / production.
5. Variables d'environnement par environnement, sans les versionner.
6. Logs + terminal dans le conteneur.
7. Migration serveur facile (tout est déjà dans git + volumes).
8. Contrainte pratique : **paiement international et accès Docker Hub depuis l'Iran**.

## 2. Tableau comparatif

| Solution | Compat. architecture | Connexion GitHub | Auto-déploiement push | Front+back simultanés | Volumes persistants | Multi-environnements | Migration | Coût/mois (2026) |
|---|---|---|---|---|---|---|---|---|
| **VPS + Docker Compose** (Hetzner, OVH, Arvan, ParsPack…) | ✅ native (le projet EST un compose) | via Actions SSH (workflows fournis) | ✅ (workflow `deploy-staging.yml`) | ✅ | ✅ disque serveur | ✅ (dossiers/compose séparés) | ✅ rsync + git | ~€4-9 (VPS seul) |
| **Coolify** (PaaS auto-hébergé sur VPS) | ✅ Dockerfile natif | ✅ OAuth GitHub intégré | ✅ webhook natif | ✅ | ✅ stockage persistant | ✅ projets séparés + **preview par PR** | ✅ (reinstall + rebrancher volumes) | VPS seul (~€4-9) + 0 € licence |
| **Dokploy** (auto-hébergé) | ✅ Dockerfile | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | VPS seul |
| **Portainer** | ⚠️ gère les conteneurs, **pas** de pipeline git | manuel | ❌ (à bricoler) | ✅ | ✅ | ⚠️ via stacks séparées | ✅ | VPS seul |
| **Railway** (SaaS) | ✅ | ✅ | ✅ | ✅ | ✅ (facturé) | ✅ projets | ⚠️ dépendance plateforme | ~$20-46 (usage) |
| **Render** (SaaS) | ✅ | ✅ | ✅ | ✅ | ✅ disque payant ($0.15-0.25/Go) | ✅ | ⚠️ | ~$13-37 |
| **DigitalOcean App Platform** | ⚠️ orienté buildpacks | ✅ | ✅ | ✅ | ⚠️ | ✅ | ⚠️ | ~$5-12 + droplet |
| **Hetzner seul** (fournisseur VPS) | = ligne « VPS » | = idem | = idem | = idem | = idem | = idem | = idem | CX22 ≈ €8.39 (post-hausse avril 2026) |

Différences notées entre Coolify et Dokploy (2026) : Coolify offre les
**déploiements de prévisualisation par pull request** (exactement le besoin
« voir mes modifs en ligne avant prod »), une bibliothèque de 280+ modèles et
la plus grande communauté ; Dokploy est plus léger (~600 Mo RAM idle) et
Swarm-natif, mais sans previews aussi matures. Portainer n'est pas un PaaS :
il manque le déclencheur git.

## 3. Contraintes pratiques (Iran)

- **Hetzner / Railway / Render / DigitalOcean** exigent un moyen de paiement international (carte/PayPal) et peuvent restreindre les comptes iraniens → à vérifier selon votre situation.
- **Docker Hub est bloqué depuis l'Iran** (constaté sur votre poste) → sur tout serveur, configurer le miroir `docker.arvancloud.ir` dans `/etc/docker/daemon.json` **avant le premier build** (procédure dans le guide).
- **Fournisseurs iraniens** (Arvan Cloud, ParsPack) : paiement en tomans, latence excellente pour vos visiteurs iraniens ; contrepartie : latence git/GitHub légèrement supérieure et débit internationaux variables. Le trafic sortant du site est faible (PDF ~227 Mo servis à la demande), c'est très jouable.
- Public cible = Iran → héberger **dans le pays** améliore nettement la vitesse pour vos apprenants (zibology.ir).

## 4. Recommandation

### Architecture retenue : VPS + Coolify, deux environnements, un seul serveur

```
┌─────────────────────────── VPS (2 vCPU / 4 Go) ───────────────────────────┐
│  Coolify (Traefik inclus, HTTPS automatique)                              │
│                                                                           │
│  Projet « zibology-staging »            Projet « zibology-production »    │
│  ├─ source : GitHub, branche main       ├─ source : GitHub, branche main  │
│  ├─ déploiement AUTO à chaque push      ├─ déploiement MANUEL (bouton     │
│  ├─ domaine : staging.zibology.ir       │   ou tag git — jamais automat.) │
│  ├─ volumes : staging-data, staging-    ├─ domaine : zibology.ir          │
│  │   content (isolés)                   ├─ volumes : prod-data,           │
│  └─ previews par pull request           │   prod-content (isolés)          │
└───────────────────────────────────────────────────────────────────────────┘
        ▲ push GitHub (main)                       ▲ déploiement volontaire
        └── auto-déploiement staging               └── workflow_dispatch / UI
```

- **Dev** = votre Docker local actuel (inchangé).
- **Staging** = auto-déployé à chaque push sur `main` ; données isolées ; `SMS_MODE=dev`, `PAYMENT_MODE=demo`.
- **Production** = même serveur, projet Coolify séparé, **déploiement strictement manuel** ; données isolées ; DNS `zibology.ir` → serveur.
- **Migration future** : n'importe quel serveur → installer Docker + Coolify, reconnecter GitHub, rsync des volumes (guide complet fourni).

### Choix du serveur

| Situation | Recommandation | Coût |
|---|---|---|
| Paiement international possible | **Hetzner CX22** (UE, fiable, 20 To de trafic) | ≈ €8.39/mois |
| Paiement en Iran uniquement | **VPS Arvan Cloud ou ParsPack** (2 vCPU / 4 Go) | équivalent en tomans |

### Alternative sans VPS

**Railway** (le plus proche de l'expérience « push → en ligne », ~$20+/mois)
si le paiement international n'est pas un frein — mais volumes facturés,
dépendance plateforme, et Sans preview PR par défaut aussi riche que Coolify.

### Écartées

- **Vercel** : pas de système de fichiers persistant → incompatible avec la persistance JSON du projet.
- **Portainer seul** : pas de CI/CD git.
- **Kubernetes** : disproportionné pour un conteneur unique.

## 5. Ce qui est déjà versionné dans ce dépôt (cette PR)

- `deploy/docker-compose.staging.yml` et `deploy/docker-compose.production.yml` (healthcheck, restart, volumes, ports distincts)
- `deploy/env/staging.env.example` (modèle sans secret)
- `.github/workflows/ci.yml` (typecheck + tests + build à chaque push/PR)
- `.github/workflows/deploy-staging.yml` (déploy staging par SSH après push — chemin « VPS nu », optionnel si Coolify)
- `.github/workflows/deploy-production.yml` (déploiement production **manuel uniquement**)
- `docs/guide-staging-coolify.md` (installation pas à pas, miroir Docker Iran inclus)
- `docs/guide-deploiement-production.md` (mise en prod, sauvegardes, migration serveur)
- `.dockerignore` complété (données runtime et docs exclues de l'image)

Aucune technologie existante n'a été remplacée ; aucun secret n'est versionné.
