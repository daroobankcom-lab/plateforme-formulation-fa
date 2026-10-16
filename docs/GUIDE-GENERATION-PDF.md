# Guide de génération des PDF pour tous les livres

Ce guide explique comment générer les fichiers PDF pour tous les livres du dépôt.

## Prérequis

Vous avez deux options :

### Option 1 : Utiliser Chrome local (recommandé)
- Node.js 22+ installé
- Chrome ou Chromium installé sur votre PC

### Option 2 : Utiliser Docker
- Docker Desktop installé et fonctionnel

## Méthode 1 : Génération avec Chrome local (la plus rapide)

### Étape 1 : Installer Chrome pour Puppeteer

```powershell
cd C:\dev\plateforme-formulation-fa
npx puppeteer browsers install chrome
```

⏱️ Cette étape télécharge Chrome (~200 MB) et prend 2-5 minutes.

### Étape 2 : Générer tous les PDF

```powershell
node scripts/generer-tous-pdf.mjs
```

⏱️ Cette étape génère 52 PDF et prend environ 10-20 minutes.

Le script va :
- Lire chaque livre dans `content/livres/[slug]/livre.html`
- Générer un PDF A4 professionnel avec images, tableaux, etc.
- Sauvegarder le PDF dans `content/books/[slug]/[slug].pdf`
- Mettre à jour `data/books.json` pour pointer vers les PDF

### Étape 3 : Rebuild Docker

```powershell
docker compose up -d --build
```

## Méthode 2 : Génération avec Docker (si Chrome n'est pas installé)

```powershell
cd C:\dev\plateforme-formulation-fa
node scripts/generer-pdf-docker.mjs
```

⏱️ Cette méthode est plus lente (construction de l'image Docker + génération) : 20-40 minutes.

Le script va :
- Créer une image Docker avec Chromium préinstallé
- Exécuter la génération des PDF dans le conteneur
- Sauvegarder les PDF dans votre dossier local

Puis rebuild :

```powershell
docker compose up -d --build
```

## Vérification

Après la génération, vérifiez que tous les PDF ont été créés :

```powershell
# Compter les PDF générés
Get-ChildItem -Path "content\books" -Recurse -Filter "*.pdf" | Measure-Object

# Vous devriez voir 52 fichiers PDF
```

## Test du téléchargement

1. Allez sur http://localhost:3000/books
2. Choisissez un livre
3. Ajoutez-le au panier
4. Finalisez l'achat (mode démo)
5. Le téléchargement doit démarrer automatiquement avec un fichier `.pdf`

## Dépannage

### Erreur : "Chrome/Chromium non trouvé"

Exécutez :
```powershell
npx puppeteer browsers install chrome
```

### Erreur : "Docker non trouvé"

Installez Docker Desktop depuis https://www.docker.com/products/docker-desktop/

### La génération est très lente

- Fermez les autres applications
- Utilisez la méthode 1 (Chrome local) au lieu de Docker
- La première génération est plus lente, les suivantes sont plus rapides

### Certains PDF sont vides ou incomplets

Vérifiez que le fichier `livre.html` existe pour ce livre :
```powershell
Test-Path "content\livres\[slug]\livre.html"
```

Si le fichier n'existe pas, le livre ne peut pas être converti en PDF.

## Structure des fichiers générés

```
content/
  books/
    [slug]/
      [slug].pdf          ← PDF généré (téléchargeable)
      [slug].zip          ← Archive HTML (optionnel)
  livres/
    [slug]/
      livre.html          ← Source HTML
      chapitres/          ← Chapitres markdown
      images/
        couverture/       ← Image de couverture
```

## Couvertures

Les couvertures sont automatiquement détectées dans :
```
content/livres/[slug]/images/couverture/
```

Si une couverture existe, elle est affichée dans la bibliothèque et sur la page de détail du livre.

## Format des PDF

- Format : A4
- Marges : 20mm haut/bas, 15mm gauche/droite
- Pied de page : numéro de page
- Images : intégrées et optimisées
- Typographie : Vazirmatn (police persane)
- Couleurs : fidèles au HTML original

## Support

Si vous rencontrez des problèmes, vérifiez :
1. Que Node.js est à jour : `node --version` (doit être 22+)
2. Que Docker fonctionne : `docker --version`
3. Les logs Docker : `docker logs formulation-fa --tail 50`
