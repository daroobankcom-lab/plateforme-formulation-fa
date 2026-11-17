#!/usr/bin/env bash
# preparer-version-serveur.sh — Version autonome du site pour serveur dédié.
# Équivalent bash du script PowerShell du même nom (usage serveur ou CI).
#
# Usage : bash scripts/preparer-version-serveur.sh   (à la racine, état commité)
#
# Le dépôt ne contient plus que l'application et son outillage d'exploitation
# (nettoyage production 2026-11) : l'archive est donc l'état HEAD intégral.

set -euo pipefail

DATE=$(date +%Y%m%d-%H%M)
mkdir -p dist
ARCHIVE="dist/zibology-serveur-$DATE.tar.gz"

git archive --format=tar.gz -o "$ARCHIVE" HEAD

echo "OK : $ARCHIVE ($(du -h "$ARCHIVE" | cut -f1))"
echo ""
echo "Sur le serveur :"
echo "  tar -xzf $ARCHIVE -C zibology && cd zibology"
echo "  cp .env.example .env && \$EDITOR .env"
echo "  docker compose -f deploy/docker-compose.production.yml up -d --build"
