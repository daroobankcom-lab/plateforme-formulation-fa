# Migration URL ciblee — ne reconstruit ni ne remplace la base de donnees.
#
# A copier/coller dans PowerShell depuis la racine du depot local, sur la branche main.
# Le script :
#   - sauvegarde les trois catalogues JSON;
#   - met le code a jour par fast-forward depuis origin/main;
#   - reporte uniquement urlSlug dans books.json/courses.json et le nouveau slug
#     de l'article concerne, en conservant les autres champs et enregistrements;
#   - reconstruit/redemarre seulement le service Docker "web" (pas de volume,
#     pas de service de base de donnees, pas de docker compose down -v).
# L'accolade de script ci-dessous permet un collage integral dans la console :
# une erreur stoppe le bloc et n'execute pas les commandes Docker restantes.

& {
# Git/Docker peuvent ecrire leur progression sur stderr meme en cas de succes.
$ErrorActionPreference = "Continue"
if (Get-Variable -Name PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue) {
  $PSNativeCommandUseErrorActionPreference = $false
}

$departementsAverifier = @()
if ($PSScriptRoot) { $departementsAverifier += $PSScriptRoot }
$departementsAverifier += (Get-Location).Path
$racine = $null
foreach ($depart in $departementsAverifier) {
  $racine = (& git -C $depart rev-parse --show-toplevel 2>$null)
  if ($LASTEXITCODE -eq 0 -and $racine) { break }
  $racine = $null
}
if (-not $racine) {
  throw "Lancez ce script depuis un dossier du depot Git local."
}
$racine = $racine.Trim()
Set-Location $racine -ErrorAction Stop

function Write-Info([string]$Message) { Write-Host "  $Message" -ForegroundColor Gray }
function Write-Ok([string]$Message) { Write-Host "[OK] $Message" -ForegroundColor Green }
function Write-Section([string]$Message) { Write-Host "`n== $Message ==" -ForegroundColor Cyan }

$catalogues = @("data/books.json", "data/courses.json", "data/articles.json")
$scriptPathsAutorises = @("scripts/appliquer-migration-urls.ps1", "appliquer-migration-urls.ps1")
$branche = (& git branch --show-current).Trim()
if ($branche -ne "main") {
  throw "Branche actuelle : '$branche'. Pour eviter toute bascule destructive, passez d'abord sur main puis relancez."
}

Write-Section "Verification de l'etat local"
$etat = @(& git status "--porcelain=v1" "--untracked-files=all")
if ($LASTEXITCODE -ne 0) { throw "Impossible de lire l'etat Git." }
foreach ($ligne in $etat) {
  if (-not $ligne -or $ligne.Length -lt 3) { continue }
  $code = $ligne.Substring(0, 2)
  $chemin = $ligne.Substring(3).Trim()
  if ($chemin.StartsWith('"') -and $chemin.EndsWith('"')) {
    $chemin = $chemin.Substring(1, $chemin.Length - 2)
  }
  if ($code -eq "??" -and $scriptPathsAutorises -contains $chemin) { continue }
  if ($catalogues -notcontains $chemin) {
    throw "Modification locale hors catalogues detectee : '$chemin'. Sauvegardez-la/committez-la puis relancez. Rien n'a ete remplace."
  }
  if ($code.Substring(0, 1) -ne " ") {
    throw "'$chemin' contient des changements deja stages. De-staggez-les puis relancez; rien n'a ete remplace."
  }
}

foreach ($fichier in $catalogues) {
  if (-not (Test-Path -LiteralPath $fichier -PathType Leaf)) {
    throw "Catalogue manquant : $fichier"
  }
}

Write-Section "Sauvegarde des catalogues locaux"
$profil = [Environment]::GetFolderPath("UserProfile")
if (-not $profil) { $profil = $env:TEMP }
$repertoireSauvegarde = Join-Path $profil ("plateforme-url-backup-" + (Get-Date -Format "yyyyMMdd-HHmmss-fff"))
New-Item -ItemType Directory -Path $repertoireSauvegarde -Force -ErrorAction Stop | Out-Null
foreach ($fichier in $catalogues) {
  $destination = Join-Path $repertoireSauvegarde ([IO.Path]::GetFileName($fichier))
  Copy-Item -LiteralPath $fichier -Destination $destination -Force -ErrorAction Stop
}
Write-Ok "Copie de secours : $repertoireSauvegarde"

function Read-JsonArray([string]$Path) {
  # .NET lit les chemins relatifs depuis C:\Windows\System32 sous Windows PowerShell;
  # utiliser explicitement la racine du depot, pas seulement Set-Location.
  $cheminAbsolu = Join-Path $racine $Path
  $texte = [IO.File]::ReadAllText($cheminAbsolu, [Text.Encoding]::UTF8)
  $donnees = ConvertFrom-Json -InputObject $texte -ErrorAction Stop
  if ($null -eq $donnees -or $donnees -isnot [System.Array]) {
    throw "Le fichier doit contenir un tableau JSON : $Path"
  }
  return ,$donnees
}

function Get-RootObjectRanges([string]$JsonText) {
  $ranges = New-Object 'System.Collections.Generic.List[object]'
  $inString = $false
  $escaped = $false
  $arrayDepth = 0
  $objectDepth = 0
  $objectStart = -1

  for ($i = 0; $i -lt $JsonText.Length; $i++) {
    $character = $JsonText[$i]
    if ($inString) {
      if ($escaped) { $escaped = $false; continue }
      if ($character -eq '\') { $escaped = $true; continue }
      if ($character -eq '"') { $inString = $false }
      continue
    }

    if ($character -eq '"') { $inString = $true; continue }
    if ($character -eq '[') { $arrayDepth++; continue }
    if ($character -eq ']') { $arrayDepth--; continue }
    if ($character -eq '{') {
      if ($arrayDepth -eq 1 -and $objectDepth -eq 0) { $objectStart = $i }
      $objectDepth++
      continue
    }
    if ($character -eq '}') {
      $objectDepth--
      if ($objectDepth -eq 0 -and $objectStart -ge 0) {
        $ranges.Add([pscustomobject]@{ Start = $objectStart; Length = $i - $objectStart + 1 })
        $objectStart = -1
      }
    }
  }

  if ($inString -or $objectDepth -ne 0 -or $arrayDepth -ne 0) {
    throw "JSON mal forme; aucune mise a jour appliquee."
  }
  return $ranges.ToArray()
}

function Set-RootJsonString([string]$ObjectJson, [string]$Name, [string]$Value) {
  $encodedValue = ConvertTo-Json -InputObject $Value -Compress -ErrorAction Stop
  $escapedName = [regex]::Escape($Name)
  $propertyPattern = '(?m)^(?<prefix>[ \t]*"' + $escapedName + '"[ \t]*:[ \t]*)"(?:\\.|[^"\\])*"'
  $propertyMatch = [regex]::Match($ObjectJson, $propertyPattern)

  if ($propertyMatch.Success) {
    $replacement = $propertyMatch.Groups["prefix"].Value + $encodedValue
    return $ObjectJson.Remove($propertyMatch.Index, $propertyMatch.Length).Insert($propertyMatch.Index, $replacement)
  }

  if ($Name -ne "urlSlug") { throw "Propriete JSON '$Name' introuvable dans un enregistrement." }
  $slugPattern = '(?m)^(?<line>[ \t]*"slug"[ \t]*:[ \t]*"(?:\\.|[^"\\])*")(?<comma>[ \t]*,)'
  $slugMatch = [regex]::Match($ObjectJson, $slugPattern)
  if (-not $slugMatch.Success) { throw "Propriete 'slug' introuvable pour ajouter urlSlug." }

  $indent = [regex]::Match($slugMatch.Groups["line"].Value, '^[ \t]*').Value
  $lineEnding = if ($ObjectJson.Contains("`r`n")) { "`r`n" } else { "`n" }
  $replacement = $slugMatch.Groups["line"].Value + $slugMatch.Groups["comma"].Value +
    $lineEnding + $indent + '"urlSlug": ' + $encodedValue + ','
  return $ObjectJson.Remove($slugMatch.Index, $slugMatch.Length).Insert($slugMatch.Index, $replacement)
}

function New-UrlSlugMap([object[]]$Records) {
  $map = @{}
  foreach ($record in $Records) {
    $idProperty = $record.PSObject.Properties["slug"]
    $urlProperty = $record.PSObject.Properties["urlSlug"]
    if ($null -eq $idProperty -or $null -eq $urlProperty) { continue }
    $id = [string]$idProperty.Value
    $urlSlug = [string]$urlProperty.Value
    if ($id -and $urlSlug) {
      if ($urlSlug -notmatch '^[a-z0-9]+(?:-[a-z0-9]+)*$') {
        throw "Slug public invalide dans la version distante : $urlSlug"
      }
      $map[$id] = $urlSlug
    }
  }
  if ($map.Count -eq 0) { throw "Aucun urlSlug trouve dans le catalogue distant." }
  return $map
}

function Patch-JsonArray([string]$Path, [hashtable]$Map, [string]$PropertyName) {
  $cheminAbsolu = Join-Path $racine $Path
  $json = [IO.File]::ReadAllText($cheminAbsolu, [Text.Encoding]::UTF8)
  $ranges = @(Get-RootObjectRanges $json)
  $edits = New-Object 'System.Collections.Generic.List[object]'
  $matches = 0

  foreach ($range in $ranges) {
    $objectJson = $json.Substring($range.Start, $range.Length)
    $record = ConvertFrom-Json -InputObject $objectJson -ErrorAction Stop
    $idProperty = $record.PSObject.Properties["slug"]
    if ($null -eq $idProperty) { continue }
    $id = [string]$idProperty.Value
    if (-not $Map.ContainsKey($id)) { continue }
    $matches++

    $currentProperty = $record.PSObject.Properties[$PropertyName]
    $currentValue = if ($null -eq $currentProperty) { "" } else { [string]$currentProperty.Value }
    $targetValue = [string]$Map[$id]
    if ($currentValue -ne $targetValue) {
      $patchedObject = Set-RootJsonString $objectJson $PropertyName $targetValue
      $edits.Add([pscustomobject]@{ Start = $range.Start; Length = $range.Length; Text = $patchedObject })
    }
  }

  foreach ($edit in ($edits | Sort-Object -Property Start -Descending)) {
    $json = $json.Remove($edit.Start, $edit.Length).Insert($edit.Start, $edit.Text)
  }

  if ($edits.Count -gt 0) {
    $temp = "$cheminAbsolu.url-migration.tmp"
    $utf8SansBom = New-Object System.Text.UTF8Encoding($false)
    [IO.File]::WriteAllText($temp, $json, $utf8SansBom)
    Move-Item -LiteralPath $temp -Destination $cheminAbsolu -Force -ErrorAction Stop
  }

  return [pscustomobject]@{ Matched = $matches; Updated = $edits.Count }
}

Write-Section "Recuperation du code officiel"
& git fetch origin --prune
if ($LASTEXITCODE -ne 0) { throw "git fetch a echoue; les catalogues locaux sont sauvegardes et inchanges." }
$ahead = (& git rev-list --count origin/main..HEAD).Trim()
if ($LASTEXITCODE -ne 0) { throw "Impossible de verifier les commits locaux." }
if ([int]$ahead -gt 0) { throw "La branche main contient des commits locaux absents d'origin/main. Rien n'a ete reinitialise." }

try {
  # Les fichiers locaux ont deja ete sauvegardes; les remettre a HEAD permet un fast-forward propre.
  foreach ($fichier in $catalogues) {
    & git restore "--source=HEAD" --staged --worktree -- $fichier
    if ($LASTEXITCODE -ne 0) { throw "Impossible de preparer '$fichier' pour le fast-forward." }
  }
  & git pull --ff-only origin main
  if ($LASTEXITCODE -ne 0) { throw "Mise a jour Git impossible en fast-forward." }

  $mapLivres = New-UrlSlugMap (Read-JsonArray "data/books.json")
  $mapCours = New-UrlSlugMap (Read-JsonArray "data/courses.json")

  foreach ($fichier in $catalogues) {
    $sourceLocale = Join-Path $repertoireSauvegarde ([IO.Path]::GetFileName($fichier))
    if (-not (Test-Path -LiteralPath $sourceLocale)) { continue }
    Copy-Item -LiteralPath $sourceLocale -Destination $fichier -Force -ErrorAction Stop
  }

  $resultatLivres = Patch-JsonArray "data/books.json" $mapLivres "urlSlug"
  $resultatCours = Patch-JsonArray "data/courses.json" $mapCours "urlSlug"

  $mapArticle = @{
    "sensory-evaluation-panel-Quantitative-Descriptive-Analysis-QDA-cosmetics" = "cosmetic-sensory-evaluation-panel-quantitative-descriptive-analysis"
  }
  $resultatArticles = Patch-JsonArray "data/articles.json" $mapArticle "slug"
}
catch {
  foreach ($fichier in $catalogues) {
    $sourceLocale = Join-Path $repertoireSauvegarde ([IO.Path]::GetFileName($fichier))
    if (Test-Path -LiteralPath $sourceLocale) {
      Copy-Item -LiteralPath $sourceLocale -Destination $fichier -Force -ErrorAction Stop
    }
  }
  throw "Echec de la migration des catalogues. Les trois fichiers JSON locaux ont ete restaures depuis $repertoireSauvegarde. Detail : $($_.Exception.Message)"
}

Write-Section "Mise a jour ciblee des catalogues"
Write-Ok "Livres : $($resultatLivres.Updated) URL(s) mise(s) a jour sur $($resultatLivres.Matched) correspondance(s)."
Write-Ok "Cours : $($resultatCours.Updated) URL(s) mise(s) a jour sur $($resultatCours.Matched) correspondance(s)."
Write-Ok "Article a slug atypique : $($resultatArticles.Updated) modification(s)."
Write-Ok "Les autres champs/enregistrements des catalogues sont conserves."
Write-Info "Comptes, achats, commandes, paniers, progression, fichiers de livres et .env n'ont pas ete touches."
Write-Info "Sauvegarde conservee dans : $repertoireSauvegarde"

Write-Section "Application du code (service web uniquement)"
$dockerComposeV2 = $false
if (Get-Command docker -ErrorAction SilentlyContinue) {
  & docker compose version *> $null
  $dockerComposeV2 = ($LASTEXITCODE -eq 0)
}

if ($dockerComposeV2) {
  & docker compose up -d --build --no-deps web
  if ($LASTEXITCODE -ne 0) {
    throw "Catalogues et code Git mis a jour, mais le build du seul service web a echoue. Les donnees restent intactes; relancez 'docker compose up -d --build --no-deps web'."
  }
  & docker compose ps web
} elseif (Get-Command docker-compose -ErrorAction SilentlyContinue) {
  & docker-compose up -d --build --no-deps web
  if ($LASTEXITCODE -ne 0) {
    throw "Catalogues et code Git mis a jour, mais le build du seul service web a echoue. Les donnees restent intactes; relancez 'docker-compose up -d --build --no-deps web'."
  }
  & docker-compose ps web
} else {
  Write-Warning "Docker Compose introuvable. Le code et les JSON sont a jour; redemarrez votre serveur local. Aucun volume ni base n'a ete reconstruit."
}

Write-Host "`nMigration URL terminee. Aucune reconstruction de base de donnees n'a ete effectuee." -ForegroundColor Green
}
