# Mise a jour du site (Windows) : recupere la derniere version depuis GitHub
# puis reconstruit le conteneur Docker. A executer depuis le dossier du projet.
#
# Usage simple :
#   powershell -ExecutionPolicy Bypass -File .\scripts\mise-a-jour-windows.ps1
#
# Options :
#   -Branche main        branche GitHub a recuperer (defaut : main)
#   -SansDocker          ne pas relancer docker compose (mise a jour Git seulement)
#
# Ce que fait le script :
#   1. affiche l'etat du depot
#   2. met de cote (git stash) les modifications non validees, sans rien supprimer
#   3. sauvegarde vos commits locaux non pousses sur une branche de secours
#   4. telecharge la derniere version depuis GitHub
#   5. place la branche demandee exactement a l'etat de GitHub
#   6. verifie que les 50 volumes sont bien presents
#   7. reconstruit et relance le site Docker

param(
  [string]$Branche = "main",
  [switch]$SansDocker
)

$ErrorActionPreference = "Stop"
# Sous PowerShell 7.3+, une commande native (git, docker) qui renvoie un code non nul
# ne doit pas interrompre le script : on gere les erreurs nous-memes.
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
  $PSNativeCommandUseErrorActionPreference = $false
}

# -- on se place a la racine du depot (le dossier parent de scripts\) --
$racine = Split-Path -Parent $PSScriptRoot
Set-Location $racine

function Titre($texte) { Write-Host ""; Write-Host "== $texte ==" -ForegroundColor Cyan }
function Ok($texte)    { Write-Host "   [OK] $texte" -ForegroundColor Green }
function Info($texte)  { Write-Host "   $texte" -ForegroundColor Gray }
function Alerte($texte){ Write-Host "   [!] $texte" -ForegroundColor Yellow }

Titre "1. Etat actuel du depot"
if (-not (Test-Path ".git")) { throw "Ce dossier n'est pas un depot Git : $racine" }
$brancheActuelle = (git branch --show-current).Trim()
Info ("Dossier   : " + $racine)
Info ("Branche   : " + $brancheActuelle)
git log --oneline -3

# -- 2. modifications non validees -> stash (rien n'est perdu) --
$modifs = git status --porcelain
if ($modifs) {
  Titre "2. Modifications locales detectees -> mise de cote (git stash)"
  $horodatage = Get-Date -Format "yyyy-MM-dd-HHmm"
  git stash push --include-untracked -m "sauvegarde-avant-maj-$horodatage"
  Ok "Modifications mises de cote. Pour les retrouver plus tard : git stash list  puis  git stash pop"
} else {
  Titre "2. Aucune modification locale non validee"
  Ok "Arbre de travail propre"
}

# -- 3. commits locaux non pousses -> branche de secours (avant tout reset) --
Titre "3. Verification des commits locaux non pousses"
$brancheActuelle = (git branch --show-current).Trim()
git fetch origin --prune *> $null
if ($brancheActuelle) {
  $nonPousses = ""
  try { $nonPousses = git log --oneline "origin/$brancheActuelle..$brancheActuelle" 2>$null } catch { $nonPousses = "" }
  if ($nonPousses) {
    $secours = "sauvegarde-local-" + (Get-Date -Format "yyyy-MM-dd-HHmm")
    Alerte "Commits locaux non presents sur GitHub : ils seront conserves dans la branche $secours"
    git branch $secours $brancheActuelle *> $null
    Ok "Branche de secours creee : $secours"
  } else {
    Ok "Aucun commit local en attente : votre travail est deja sur GitHub"
  }
}

# -- 4. telechargement de la derniere version --
Titre "4. Telechargement de la derniere version depuis GitHub"
git fetch origin --prune --tags
Ok "Recuperation terminee"

# -- 5. bascule sur la branche demandee, a l'identique de GitHub --
Titre "5. Passage sur la branche '$Branche' a l'etat exact de GitHub"
git checkout $Branche
if ($LASTEXITCODE -ne 0) { throw "Branche '$Branche' introuvable. Branches disponibles : `n$(git branch -a)" }
git reset --hard "origin/$Branche"
if ($LASTEXITCODE -ne 0) { throw "Impossible de pointer sur origin/$Branche. Verifiez que 'git fetch origin' a bien fonctionne." }
$commit = (git rev-parse --short HEAD).Trim()
$date   = (git log -1 --format=%ci).Trim()
Ok "Commit installe : $commit ($date)"

# -- 6. controle des livres et des donnees --
Titre "6. Controle du contenu"
if (Test-Path ".\content\livres") {
  $volumes = (Get-ChildItem ".\content\livres" -Directory).Count
  if ($volumes -ge 50) { Ok "$volumes dossiers de livres dans content\livres" }
  else { Alerte "Seulement $volumes dossiers dans content\livres (52 attendus)" }
} else {
  Alerte "content\livres est absent : le telechargement est probablement incomplet"
}
if (Test-Path ".\content\books") {
  $pdf = (Get-ChildItem ".\content\books" -Recurse -Filter *.pdf -ErrorAction SilentlyContinue).Count
  Info "$pdf fichier(s) PDF dans content\books"
}
Info "Vos donnees personnelles (comptes, achats, messages) sont dans .\data : elles ne sont pas touchees."

# -- 7. reconstruction Docker --
if ($SansDocker) {
  Titre "7. Docker ignore (-SansDocker)"
} else {
  Titre "7. Reconstruction et redemarrage du site Docker"
  docker compose version *> $null
  if ($LASTEXITCODE -eq 0) {
    $compose = "docker compose"
  } elseif (Get-Command docker-compose -ErrorAction SilentlyContinue) {
    $compose = "docker-compose"
  } else {
    Alerte "Docker n'est pas trouve dans le PATH : lancez Docker Desktop, puis relancez ce script."
    Write-Host "   Mise a jour Git terminee, sans reconstruction du conteneur." -ForegroundColor Yellow
    exit 1
  }
  Info "Commande utilisee : $compose up -d --build"
  Invoke-Expression "$compose up -d --build"
  if ($LASTEXITCODE -ne 0) { throw "Echec de la reconstruction Docker (lisez les messages ci-dessus)." }
  Ok "Conteneur reconstruit"
  Titre "8. Etat du conteneur"
  Invoke-Expression "$compose ps"
  Write-Host ""
  Write-Host "   Site      : http://localhost:3000" -ForegroundColor Green
  Write-Host "   Admin     : http://localhost:3000/admin/login" -ForegroundColor Green
  Write-Host "   Journaux  : $compose logs -f web   (Ctrl+C pour quitter)" -ForegroundColor Gray
}

Write-Host ""
Write-Host "Mise a jour terminee." -ForegroundColor Green
