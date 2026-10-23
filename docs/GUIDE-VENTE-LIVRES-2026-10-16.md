# 🛒 Système de vente de livres numériques — Guide complet

> **Mise à jour 22 octobre 2026 :** les routes de paiement actuelles sont `/checkout/success/[ref]` et `/checkout/failure`. Les anciens chemins `/checkout/succes/[ref]` et `/checkout/echec` restent disponibles via redirection permanente 308.

**PR :** https://github.com/daroobankcom-lab/plateforme-formulation-fa/pull/5  
**Date :** 16 octobre 2026  
**Build :** ✅ 45 pages (Next.js 16.4.0, Turbopack)

---

## ✅ Ce qui a été construit

### 1. Catalogue complet (55 livres)

- **3 livres existants** (démo) + **52 volumes importés** depuis `content/livres`
- **ZIP créés automatiquement** pour chaque livre (HTML + images) dans `content/books/<slug>/`
- **Prix par défaut** : 190 000 toman (modifiable)
- **Script d'import** : `scripts/importer-livres.mjs` (réutilisable)

### 2. Panier côté serveur

- **lib/cart.ts** : panier lié à un cookie signé, stocké dans `data/carts.json`
- **Sécurité** : prix toujours recalculé côté serveur (jamais envoyé par le navigateur)
- **APIs** :
  - `GET /api/cart` → lire le panier
  - `POST /api/cart` → ajouter un article
  - `DELETE /api/cart` → retirer un article ou vider

### 3. Commandes et paiement

- **lib/orders.ts** : gestion des commandes dans `data/orders.json`
- **lib/payment.ts** : abstraction de paiement
  - Mode `demo` (par défaut) : confirmation immédiate, sans paiement réel
  - Mode `zarinpal` / `idpay` : vraie passerelle (nécessite clés + domaine HTTPS)
- **APIs** :
  - `POST /api/checkout` → créer une commande depuis le panier
  - `GET /api/payment/callback` → retour de la passerelle
  - `GET /api/orders/[ref]` → lire une commande

### 4. Pages utilisateur

| Page | Description |
|---|---|
| `/cart` | سبد خرید (panier) : lignes, quantités, total, bouton checkout |
| `/checkout/succes/[ref]` | Page de succès avec téléchargement automatique |
| `/checkout/echec` | Page d'échec de paiement |

### 5. Composants UI

- **CartIcon** : icône panier avec badge compteur (dans le header)
- **AjouterPanier** : bouton d'ajout au panier (remplace `Acheter` sur les livres)
- **Header** : lien «سبد خرید» ajouté à la navigation

### 6. Téléchargement automatique

- Après paiement, le **premier livre se télécharge automatiquement** (sans clic)
- **Boutons de téléchargement** pour les livres suivants
- Tous les achats restent dans **«کتابخانه من»** (espace personnel) pour re-téléchargement

---

## 🚀 Comment tester (sur votre PC)

### 1. Récupérer les changements

```powershell
cd C:\dev\plateforme-formulation-fa
git pull origin arena/f39e45d6-plateforme-formulation-fa
```

### 2. Ajouter PAYMENT_MODE dans .env

```powershell
# Ouvrir .env et ajouter cette ligne :
PAYMENT_MODE=demo
```

### 3. Rebuild Docker

```powershell
docker compose up -d --build
```

⏱️ ~2-3 minutes (le build compile 45 pages + copie les 52 ZIP)

### 4. Tester le parcours complet

1. **Aller sur** http://localhost:3000/books
2. **Cliquer sur un livre** → page détail
3. **Cliquer «افزودن به سبد خرید»** (ajouter au panier)
4. **Icône panier** dans le header (badge avec compteur)
5. **Cliquer sur l'icône** → page /cart
6. **Vérifier** : lignes, prix, total
7. **Cliquer «تکمیل خرید»** (compléter l'achat)
8. **Redirection** → /checkout/succes/ORD-2026-00001
9. **Téléchargement automatique** du premier livre (ZIP)
10. **Aller sur** /account → «کتابخانه من» → voir tous les achats

---

## 📦 Structure des fichiers

### Nouveaux fichiers (75)

```
app/
├── cart/page.tsx                    # Page panier
├── checkout/
│   ├── succes/[ref]/page.tsx        # Page succès + téléchargement auto
│   └── echec/page.tsx               # Page échec
└── api/
    ├── cart/route.ts                # CRUD panier
    ├── checkout/route.ts            # Créer commande
    ├── orders/[ref]/route.ts        # Lire commande
    └── payment/callback/route.ts    # Retour passerelle

lib/
├── cart.ts                          # Logique panier (cookie signé)
├── orders.ts                        # Logique commandes
└── payment.ts                       # Abstraction paiement

components/
├── CartIcon.tsx                     # Icône panier + badge
└── AjouterPanier.tsx                # Bouton ajout au panier

content/books/
├── aloe-vera-fa/aloe-vera-fa.zip    # 52 ZIP de livres
├── antioxidant-fa/antioxidant-fa.zip
└── ... (52 volumes)

data/
├── books.json                       # 55 livres (3 démo + 52 importés)
├── carts.json                       # Paniers (créé automatiquement)
└── orders.json                      # Commandes (créé automatiquement)

scripts/
└── importer-livres.mjs              # Script d'import (réutilisable)
```

### Fichiers modifiés

- `components/Header.tsx` : ajout CartIcon + lien navigation
- `components/Icon.tsx` : ajout icônes `cart` et `download`
- `app/books/[slug]/page.tsx` : `Acheter` → `AjouterPanier`
- `.env.example` : ajout `PAYMENT_MODE` + clés Zarinpal/IDPay
- `.gitignore` + `.dockerignore` : ajout `carts.json` et `orders.json`

---

## 💰 Prix des livres

### Prix par défaut

**190 000 toman** par livre (défini dans `scripts/importer-livres.mjs`)

### Modifier les prix

**Option 1 : Via l'admin** (recommandé)
- Aller sur http://localhost:3000/admin/books
- Modifier le prix de chaque livre individuellement
- Changement immédiat (pas de rebuild)

**Option 2 : Via le script** (tous les livres)
- Modifier `PRIX_DEFAUT` dans `scripts/importer-livres.mjs`
- Relancer le script : `node scripts/importer-livres.mjs`
- Rebuild : `docker compose up -d --build`

**Option 3 : Éditer books.json directement**
- Modifier `data/books.json` (prix en toman)
- Changement immédiat (pas de rebuild, volume monté)

---

## 💳 Passerelle de paiement

### Mode démo (par défaut)

```env
PAYMENT_MODE=demo
```

- **Comportement** : confirmation immédiate, aucun paiement réel
- **Usage** : tester le parcours complet sans configurer de passerelle
- **Production** : ❌ ne pas utiliser en production (pas d'argent encaissé)

### Mode réel (Zarinpal / IDPay)

```env
PAYMENT_MODE=zarinpal
ZARINPAL_MERCHANT_ID=votre_merchant_id
ZARINPAL_SANDBOX=false  # true pour tester
```

⚠️ **Important** : une vraie passerelle ne peut pas rappeler `http://localhost:3000`  
👉 **Domaine HTTPS public requis** avant d'activer un paiement réel

**À implémenter** : `lib/payment.ts` contient la structure, mais les appels API vers Zarinpal/IDPay doivent être codés (1-2 heures de travail).

---

## 🔒 Sécurité

### Panier

- ✅ Cookie signé HMAC (ne peut pas être falsifié)
- ✅ Prix toujours recalculé côté serveur depuis le catalogue
- ✅ Validation des produits (existence, publication)

### Commandes

- ✅ Statut `en_attente` → `paye` uniquement après vérification
- ✅ Total figé au moment de la commande (ne change pas si prix modifié après)
- ✅ Vérification d'email (utilisateur doit être connecté)

### Téléchargements

- ✅ Route protégée `/api/books/download/[slug]` vérifie `possede(email, "book", slug)`
- ✅ Fichiers hors de `public/` (non accessibles directement)
- ✅ Seul l'acheteur peut télécharger

---

## 📊 Données persistantes

### Volume Docker monté

```yaml
# docker-compose.yml
volumes:
  - ./data:/app/data      # ← livres, achats, paniers, commandes
  - ./content:/app/content  # ← fichiers ZIP
```

✅ **Les commandes survivent au rebuild** (`docker compose up -d --build`)  
✅ **Les paniers sont conservés** (cookie + fichier)  
✅ **Les achats restent dans le compte** (data/purchases.json)

### Fichiers ignorés par Git

```gitignore
data/carts.json      # Paniers (données temporaires)
data/orders.json     # Commandes (données clients)
```

---

## 🧪 Scénarios de test

### Test 1 : Ajouter au panier sans compte

1. Aller sur /books (non connecté)
2. Cliquer «افزودن به سبد خرید»
3. ✅ Article ajouté au panier (cookie)
4. Cliquer «تکمیل خرید»
5. ✅ Redirection vers /login?next=/cart
6. Se connecter → retour automatique au panier

### Test 2 : Achat multiple

1. Ajouter 3 livres au panier
2. Aller sur /cart → vérifier 3 lignes
3. Retirer 1 livre
4. ✅ Total recalculé
5. «تکمیل خرید» → paiement démo
6. ✅ 2 téléchargements (1 auto + 1 bouton)
7. Vérifier /account → 2 livres dans «کتابخانه من»

### Test 3 : Re-téléchargement

1. Acheter un livre
2. Aller sur /account
3. Cliquer «⬇ دانلود» sur le livre
4. ✅ Téléchargement fonctionne (même après déconnexion/reconnexion)

### Test 4 : Panier persistant

1. Ajouter 2 livres au panier
2. Fermer le navigateur
3. Rouvrir http://localhost:3000/cart
4. ✅ Panier toujours là (cookie + fichier)

---

## 🐛 Dépannage

### Les livres n'apparaissent pas dans /books

**Cause** : `data/books.json` n'a pas été mis à jour  
**Solution** :
```powershell
# Sur votre PC
node scripts/importer-livres.mjs
docker compose up -d --build
```

### Le téléchargement ne se lance pas

**Cause** : le fichier ZIP n'existe pas dans `content/books/<slug>/`  
**Solution** :
```powershell
# Vérifier
dir C:\dev\plateforme-formulation-fa\content\books\niacinamide-fa\
# Doit contenir niacinamide-fa.zip
```

### Le panier est vide après avoir ajouté un article

**Cause** : cookie non défini ou expiré  
**Solution** :
- Vérifier que `AUTH_SECRET` est défini dans `.env` (min 32 caractères)
- Vider les cookies du navigateur et réessayer

### Erreur «سبد خرید شما خالی است» au checkout

**Cause** : le panier a été vidé entre-temps  
**Solution** : ajouter à nouveau les articles

---

## 📈 Prochaines étapes

### Court terme

1. **Tester le parcours complet** (voir section «Comment tester»)
2. **Ajuster les prix** via l'admin (http://localhost:3000/admin/books)
3. **Vérifier les téléchargements** (ouvrir les ZIP, vérifier le contenu HTML)

### Moyen terme

4. **Configurer une vraie passerelle** (Zarinpal/IDPay) quand le domaine HTTPS est prêt
5. **Implémenter les appels API** dans `lib/payment.ts` (1-2 heures)
6. **Ajouter des coupons de réduction** (extension de `lib/orders.ts`)

### Long terme

7. **Lecture en ligne** : route `/books/[slug]/lire` pour lire le HTML directement dans le navigateur
8. **Notifications email** : envoi automatique des liens de téléchargement après achat
9. **Statistiques avancées** : graphiques de ventes dans /admin

---

## 📝 Notes techniques

### Pourquoi ZIP et pas PDF ?

- Les 52 volumes sont des **HTML avec images** (pas de PDF générés)
- ZIP = format universel, extractible partout
- L'utilisateur peut ouvrir `livre.html` dans son navigateur
- Option future : générer des PDF via Puppeteer/WeasyPrint

### Pourquoi prix unique ?

- Simplicité pour l'import automatique
- Les prix peuvent être ajustés individuellement via l'admin
- Option future : prix par catégorie (débutant/intermédiaire/avancé)

### Pourquoi mode démo ?

- Permet de tester le parcours complet sans configurer de passerelle
- Sécurisé : aucun paiement réel n'est effectué
- Production : activer Zarinpal/IDPay avec domaine HTTPS

---

## 🎯 Résumé

| Exigence | État | Implémentation |
|---|---|---|
| 1. Sélection du livre | ✅ | `/books` + `/books/[slug]` avec bouton `AjouterPanier` |
| 2. Ajout au panier | ✅ | `lib/cart.ts` + `POST /api/cart` + `CartIcon` dans header |
| 3. Paiement | ✅ | `lib/payment.ts` + `POST /api/checkout` (mode démo) |
| 4. Téléchargement auto | ✅ | `/checkout/succes/[ref]` avec `<a download>` auto |
| 5. Accès depuis le compte | ✅ | `/account` → «کتابخانه من» avec boutons de re-téléchargement |

**Parcours complet** : sélection → panier → paiement → téléchargement auto → compte ✅

---

*Construit par Arena.ai — 16 octobre 2026*
