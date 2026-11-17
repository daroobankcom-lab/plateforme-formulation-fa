# preparer-version-serveur.ps1 — Version autonome du site pour serveur dédié.
#
# Produit dist/zibology-serveur-<date>.tar.gz : l'état COMMITÉ (HEAD) du dépôt,
# qui ne contient plus que l'application, ses données et son outillage
# d'exploitation (nettoyage production 2026-11 : skills, livraisons DOCX,
# tools, docs et vidéos de marque ont été retirés du dépôt).
#
# Usage (PowerShell, à la racine du dépôt, après avoir commité vos changements) :
#   .\scripts\preparer-version-serveur.ps1
#
# Sur le serveur :
#   tar -xzf zibology-serveur-<date>.tar.gz
#   cd zibology-serveur && cp .env.example .env && nano .env
#   docker compose -f deploy/docker-compose.production.yml up -d --build
#
# NB : l'archive est tirée de HEAD. Les changements non commités ne sont pas
# inclus.

$ErrorActionPreference = "Stop"

$date = Get-Date -Format "yyyyMMdd-HHmm"
$outDir = Join-Path (Get-Location) "dist"
if (-not (Test-Path $outDir)) { New-Item -ItemType Directory -Path $outDir | Out-Null }
$archive = Join-Path $outDir "zibology-serveur-$date.tar.gz"

Write-Host "Creation de l'archive : $archive"
& git archive --format=tar.gz -o $archive HEAD
if ($LASTEXITCODE -ne 0) { throw "git archive a echoue (code $LASTEXITCODE)" }

$taille = [math]::Round((Get-Item $archive).Length / 1MB, 1)
Write-Host "OK : $archive ($taille Mo)"
Write-Host ""
Write-Host "Contenu : app/ components/ lib/ data/ content/ public/ scripts/"
Write-Host " + Dockerfile, docker/, deploy/, .github/, .env.example"
