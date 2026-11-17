#!/usr/bin/env bash
# preparer-version-serveur.sh — Version autonome du site pour serveur dédié.
# Équivalent bash du script PowerShell du même nom (usage direct sur le serveur
# ou en CI). Classification : docs/audit-fichiers-production.md
#
# Usage : bash scripts/preparer-version-serveur.sh   (à la racine, état commité)

set -euo pipefail

EXCLUSIONS=(
  "skills"
  "livraisons-scripts-docx"
  "tools"
  "docs"
  "public/videos"
  "AGENTS.md"
  "docker/patch-blog-113.tar.gz"
)

DATE=$(date +%Y%m%d-%H%M)
mkdir -p dist
ARCHIVE="dist/zibology-serveur-$DATE.tar.gz"

SPEC=(HEAD)
for e in "${EXCLUSIONS[@]}"; do SPEC+=(":!$e"); done

git archive --format=tar.gz -o "$ARCHIVE" "${SPEC[@]}"

echo "OK : $ARCHIVE ($(du -h "$ARCHIVE" | cut -f1))"
echo "Exclus : ${EXCLUSIONS[*]}"
echo ""
echo "Sur le serveur :"
echo "  tar -xzf $ARCHIVE -C zibology && cd zibology"
echo "  cp .env.example .env && \$EDITOR .env"
echo "  docker compose -f deploy/docker-compose.production.yml up -d --build"
