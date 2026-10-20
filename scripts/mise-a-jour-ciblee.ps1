# Mise a jour ciblee (Windows) : recupere les modifs GitHub sans ecraser les donnees locales
# et ne reconstruit Docker QUE si le code l'exige.
#
# Usage (copier-coller) :
#   powershell -ExecutionPolicy Bypass -File .\scripts\mise-a-jour-ciblee.ps1
# Options :
#   -Branche main          branche GitHub a suivre (defaut: main)
#   -ForceRebuild          forcer un rebuild meme si inutile
#
# Ce que fait le script :
#   1. verifie le depot + preserve automatiquement data/*.json perso (gitignore)
#   2. git fetch + liste des fichiers modifies depuis origin/main (sans rien ecraser encore)
#   3. git stash des modifs locales versionnees (securite), puis fast-forward sur origin/Branche
#   4. decide : rebuild cible (Dockerfile, package.json, app/, lib/, components/, public/, next.config.ts)
#              ou simple restart (data/*.json catalogue, content/books/*.pdf, docs/)
#   5. redemarre uniquement le service 'web'
#
# Donnees PRESERVEES : .env, data/users.json, data/purchases.json, data/carts.json,
# data/orders.json, data/messages.json, data/distribution.json, data/revoked.json, data/corrompus/
# -> tous dans .gitignore + volumes Docker ./data:/app/data et ./content:/app/content (voir docker-compose.yml)

param(
  [string]$Branche = "main",
  [switch]$ForceRebuild
)

$ErrorActionPreference = "Continue"
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
  $PSNativeCommandUseErrorActionPreference = $false
}

$racine = Split-Path -Parent $PSScriptRoot
if (-not $racine -or $racine -eq "") { $racine = (Get-Location).Path }
Set-Location $racine

function Titre($t) { Write-Host ""; Write-Host "== $t ==" -ForegroundColor Cyan }
function Ok($t) { Write-Host "   [OK] $t" -ForegroundColor Green }
function Info($t) { Write-Host "   $t" -ForegroundColor Gray }
function Alerte($t) { Write-Host "   [!] $t" -ForegroundColor Yellow }

Titre "1. Etat actuel"
if (-not (Test-Path ".git")) { throw "Pas un depot Git : $racine" }
$brancheActuelle = (git branch --show-current 2>$null).Trim()
if (-not $brancheActuelle) { $brancheActuelle = "main" }
Info "Dossier   : $racine"
Info "Branche   : $brancheActuelle -> $Branche (origin/$Branche)"
git log --oneline -3
Write-Host ""
git status --short | ForEach-Object { Info $_ }

# -- Donnees locales : rappel (jamais ecrasees par git)
Titre "2. Donnees locales (preservees)"
$dossiersPreserves = @("data/users.json","data/purchases.json","data/carts.json","data/orders.json","data/messages.json","data/distribution.json",".env")
$preservesTrouves = 0
foreach ($f in $dossiersPreserves) {
  if (Test-Path $f) { $preservesTrouves++; Info "$f : present (ne sera PAS ecrase)" }
}
if ($preservesTrouves -eq 0) { Info "Aucun fichier perso detecte (premier lancement) - OK" }
Info "Raison : ces fichiers sont dans .gitignore + montes en volume Docker ./data:/app/data et ./content:/app/content"
Write-Host ""

Titre "3. Recuperation des modifs GitHub (sans ecraser)"
# fetch silencieux (le "From https://..." sur stderr n'est pas une erreur)
git fetch origin --prune --quiet 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
  Alerte "git fetch a echoue - verifiez votre connexion / proxy"
  git fetch origin --prune
  if ($LASTEXITCODE -ne 0) { throw "Fetch impossible" }
}
Ok "origin/$Branche pret"

# liste des fichiers qui vont changer
$diff = git diff --name-only "HEAD" "origin/$Branche" 2>$null
if (-not $diff) {
  Ok "Deja a jour avec origin/$Branche - aucun fichier a integrer"
  # meme si 0 diff, on verifie quand meme le conteneur
  Titre "4. Services Docker (verification)"
  docker compose ps 2>$null
  if ($LASTEXITCODE -ne 0) { docker-compose ps 2>$null }
  Write-Host ""
  Ok "Termine - rien a reconstruire"
  exit 0
}

Titre "Fichiers qui vont etre mis a jour"
$diff | ForEach-Object { Info "  $_" }

# -- Stash uniquement les fichiers versionnes modifies (pas data perso)
$modifs = git status --porcelain 2>$null
if ($modifs) {
  $nb = ($modifs | Measure-Object).Count
  Alerte "$nb fichier(s) local(aux) versionne(s) mis de cote (stash) par securite - voir git stash list"
  $horodatage = Get-Date -Format "yyyyMMdd-HHmm"
  git stash push --keep-index -m "sauvegarde-ciblee-avant-maj-$horodatage" *> $null
}

Titre "4. Application ciblee (git fast-forward)"
# on reste simple : checkout de la branche suivie puis merge ff-only
# (pas de reset --hard destructif sur les fichiers ignores)
$checkoutOk = $true
git checkout $Branche 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
  git checkout -b $Branche "origin/$Branche" 2>&1 | Out-Null
  $checkoutOk = ($LASTEXITCODE -eq 0)
}
if (-not $checkoutOk) { throw "Impossible de passer sur $Branche" }

git merge --ff-only "origin/$Branche" 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
  Alerte "Fast-forward impossible (commits locaux divergents) - passage en rebase leger"
  git pull --rebase --autostash origin $Branche
  if ($LASTEXITCODE -ne 0) { throw "Rebase echoue - resolvez les conflits manuellement puis relancez" }
}
$commit = (git rev-parse --short HEAD).Trim()
Ok "Code a jour : $commit (origin/$Branche)"

Titre "5. Que faut-il redemarrer ? (analyse ciblee)"
# regles : qu'est-ce qui exige un rebuild de l'image ?
$patternsRebuild = @(
  "Dockerfile","docker-compose.yml","docker/entrypoint.sh",
  "package.json","package-lock.json","next.config.ts","next.config.js","tsconfig.json",
  "app/","components/","lib/","public/","styles/","middleware.ts"
)
# qu'est-ce qui se contente d'un restart (fichiers montes en volume ou hot-reload via relecture fichier) ?
$patternsRestartSeul = @(
  "data/books.json","data/courses.json","data/articles.json","data/cours-contenu.json","data/faq.json",
  "content/books/",".env.example","README.md","docs/","scripts/"
)

$besoinRebuild = $ForceRebuild.IsPresent
$raison = "ForceRebuild demande"
if (-not $besoinRebuild) {
  foreach ($pat in $patternsRebuild) {
    if ($diff | Where-Object { $_ -like "$pat*" -or $_ -eq $pat }) {
      $besoinRebuild = $true
      $raison = "fichier code/image modifie : $pat"
      break
    }
  }
}

$besoinRestartSeul = $false
if (-not $besoinRebuild) {
  foreach ($pat in $patternsRestartSeul) {
    if ($diff | Where-Object { $_ -like "$pat*" -or $_ -eq $pat }) {
      $besoinRestartSeul = $true
      break
    }
  }
  # Tout autre fichier non classe -> par defaut rebuild leger par securite
  if (-not $besoinRestartSeul) {
    $besoinRebuild = $true
    $raison = "fichier non classe - rebuild par securite"
  }
}

if ($besoinRebuild) {
  Info "Decision : REBUILD cible du service 'web' ($raison)"
} elseif ($besoinRestartSeul) {
  Info "Decision : simple RESTART de 'web' (catalogue / contenu monte en volume : ./data:/app/data)"
  Info "Pas de reconstruction d'image - donnees intactes"
} else {
  Info "Decision : aucune action Docker (ex: docs seuls)"
}

Titre "6. Action Docker ciblee"
# detection compose
$compose = $null
docker compose version 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) { $compose = "docker compose" }
elseif (Get-Command docker-compose -ErrorAction SilentlyContinue) { $compose = "docker-compose" }

if (-not $compose) {
  Alerte "Docker Compose non trouve - mise a jour Git terminee, redemarre Docker Desktop puis : $compose up -d web"
} else {
  if ($besoinRebuild) {
    Info "$compose build web (couche Docker mise en cache - pas un rebuild complet systeme)"
    Invoke-Expression "$compose build web"
    if ($LASTEXITCODE -ne 0) { throw "Build echoue - lisez les logs ci-dessus" }
    Ok "Image 'web' reconstruite (seulement ce service)"
    Info "$compose up -d web (redemarre uniquement web)"
    Invoke-Expression "$compose up -d web"
  } elseif ($besoinRestartSeul) {
    Info "$compose restart web"
    Invoke-Expression "$compose restart web"
    if ($LASTEXITCODE -ne 0) {
      Info "$compose up -d web"
      Invoke-Expression "$compose up -d web"
    }
  } else {
    Info "Aucun conteneur a toucher"
  }
  if ($LASTEXITCODE -ne 0) { throw "Commande Docker echouee" }
  if ($besoinRebuild -or $besoinRestartSeul) { Ok "Service 'web' a jour" }
}

Titre "7. Etat final"
git log --oneline -3
Write-Host ""
if ($compose) { Invoke-Expression "$compose ps" }
Write-Host ""
Write-Host "   Site   : http://localhost:3000" -ForegroundColor Green
Write-Host "   Admin  : http://localhost:3000/admin/login" -ForegroundColor Green
Write-Host ""
Info "Donnees locales intactes : verifiez avec : dir data\*.json  et  type data\users.json"
Write-Host ""
Write-Host "Mise a jour ciblee terminee." -ForegroundColor Green
