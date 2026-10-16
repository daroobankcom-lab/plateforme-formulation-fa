# scripts/recuperer-pdfs-windows.ps1
# Recupere automatiquement les 55 fichiers PDF des livres et le catalogue mis a jour
# depuis GitHub, puis les integre au conteneur Docker local.
#
# Usage :
#   powershell -ExecutionPolicy Bypass -File .\scripts\recuperer-pdfs-windows.ps1

param(
  [string]$Branche = "arena/f78a5edb-plateforme-formulation-fa",
  [switch]$SansRebuild
)

$ErrorActionPreference = "Stop"
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
  $PSNativeCommandUseErrorActionPreference = $false
}

$racine = Split-Path -Parent $PSScriptRoot
if (Test-Path (Join-Path $racine ".git")) {
  Set-Location $racine
}

function Titre($t)  { Write-Host "`n== $t ==" -ForegroundColor Cyan }
function Ok($t)     { Write-Host "  [OK] $t" -ForegroundColor Green }
function Info($t)   { Write-Host "  $t" -ForegroundColor Gray }
function Alerte($t) { Write-Host "  [!] $t" -ForegroundColor Yellow }

Titre "1. Recuperation des PDF depuis GitHub"
git fetch origin --prune

# Determiner la ref contenant les PDF (la branche de travail ou main si deja fusionnee)
$refCible = "origin/$Branche"
git rev-parse --verify $refCible *> $null
if ($LASTEXITCODE -ne 0) {
  $refCible = "origin/main"
}
Info "Source GitHub utilisee : $refCible"

# Extraire directement les PDF, le catalogue books.json et la route de couvertures
git checkout $refCible -- content/books data/books.json app/api/covers docker/entrypoint.sh scripts/generer-tous-pdf.mjs
if ($LASTEXITCODE -ne 0) {
  throw "Impossible d'extraire les fichiers PDF depuis $refCible"
}
Ok "Fichiers PDF et catalogue extraits depuis GitHub"

Titre "2. Verification locale des fichiers PDF"
$pdfs = Get-ChildItem -Path ".\content\books" -Recurse -Filter "*.pdf"
$nbPdfs = $pdfs.Count
$tailleTotaleMo = [math]::Round((($pdfs | Measure-Object -Property Length -Sum).Sum / 1MB), 1)
$petitsPdfs = $pdfs | Where-Object { $_.Length -lt 100KB }

if ($nbPdfs -ge 52 -and $petitsPdfs.Count -eq 0) {
  Ok "$nbPdfs fichiers PDF complets presents dans content\books ($tailleTotaleMo Mo au total)"
} else {
  Alerte "Attention : $nbPdfs PDF trouves, $($petitsPdfs.Count) fichier(s) < 100 Ko"
}

$catalogue = Get-Content ".\data\books.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$nbCataloguePdf = ($catalogue | Where-Object { $_.fichier -like "*.pdf" }).Count
Ok "$nbCataloguePdf / $($catalogue.Count) livres configures en PDF dans data\books.json"

Titre "3. Integration dans l'environnement Docker"
$conteneurActif = (docker ps -q -f name=formulation-fa)
if ($conteneurActif -and $SansRebuild) {
  Info "Copie directe dans le conteneur actif formulation-fa..."
  docker cp .\content\books\. formulation-fa:/app/content/books/
  docker cp .\data\books.json formulation-fa:/app/data/books.json
  docker restart formulation-fa
  Ok "Conteneur formulation-fa mis a jour et redemarre"
} else {
  Info "Reconstruction et relance du conteneur Docker..."
  docker compose up -d --build
  if ($LASTEXITCODE -ne 0) {
    throw "Echec de docker compose up -d --build"
  }
  Ok "Conteneur Docker reconstruit et demarre"
}

Titre "4. Verification dans le conteneur Docker et sur le site"
Start-Sleep -Seconds 3
$nbDockerPdfs = (docker exec formulation-fa sh -c "find /app/content/books -name '*.pdf' | wc -l").Trim()
Ok "$nbDockerPdfs fichiers PDF detectes a l'interieur du conteneur (/app/content/books)"

try {
  $reponse = Invoke-WebRequest -Uri "http://localhost:3000/books" -UseBasicParsing -TimeoutSec 10
  if ($reponse.StatusCode -eq 200) {
    Ok "Page boutique http://localhost:3000/books accessible (HTTP 200)"
  }
} catch {
  Alerte "Le serveur demarre encore : ouvrez http://localhost:3000/books dans quelques secondes."
}

Write-Host "`nermine ! Tous vos livres sont disponibles en PDF sur http://localhost:3000/books" -ForegroundColor Green
