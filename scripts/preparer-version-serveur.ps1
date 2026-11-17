# preparer-version-serveur.ps1 — Version autonome du site pour serveur dédié.
#
# Produit dist/zibology-serveur-<date>.tar.gz contenant EXCLUSIVEMENT les
# fichiers nécessaires à l'installation, au build et à l'exécution du site
# (classification détaillée : docs/audit-fichiers-production.md).
#
# Usage (PowerShell, à la racine du dépôt, après avoir commité vos changements) :
#   .\scripts\preparer-version-serveur.ps1
#
# Sur le serveur :
#   tar -xzf zibology-serveur-<date>.tar.gz
#   cd zibology-serveur && cp .env.example .env && nano .env
#   docker compose -f deploy/docker-compose.production.yml up -d --build
#
# NB : l'archive est tirée de l'état COMMITÉ (HEAD). Les changements non
# commités ne sont pas inclus.

$ErrorActionPreference = "Stop"

# Éléments exclus : développement, agents IA, livraisons DOCX, docs internes,
# animation non référencée (justification : docs/audit-fichiers-production.md)
$exclusions = @(
  "skills",
  "livraisons-scripts-docx",
  "tools",
  "docs",
  "public/videos",
  "AGENTS.md",
  "docker/patch-blog-113.tar.gz"
)

$date = Get-Date -Format "yyyyMMdd-HHmm"
$outDir = Join-Path (Get-Location) "dist"
if (-not (Test-Path $outDir)) { New-Item -ItemType Directory -Path $outDir | Out-Null }
$archive = Join-Path $outDir "zibology-serveur-$date.tar.gz"

# git archive avec pathspecs d'exclusion (nécessite git >= 1.9 ; le format
# ':!chemin' exclut le chemin de l'archive)
$spec = @("HEAD") + ($exclusions | ForEach-Object { ":!$_" })

Write-Host "Creation de l'archive : $archive"
& git archive --format=tar.gz -o $archive @spec
if ($LASTEXITCODE -ne 0) { throw "git archive a echoue (code $LASTEXITCODE)" }

$taille = [math]::Round((Get-Item $archive).Length / 1MB, 1)
Write-Host "OK : $archive ($taille Mo)"
Write-Host ""
Write-Host "Contenu principal attendu : app/ components/ lib/ data/ content/ public/"
Write-Host " + Dockerfile, docker/, deploy/, scripts/, .github/, .env.example"
Write-Host "Exclus : $($exclusions -join ', ')"
