#!/bin/sh
# Premier demarrage et synchronisation des PDF des livres
set -e
if [ ! -f /app/data/books.json ]; then
  cp -r /app/data-seed/. /app/data/
  echo "[entrypoint] Donnees initiales copiees dans /app/data"
fi
if [ ! -d /app/content/books ] || [ -z "$(ls -A /app/content/books 2>/dev/null)" ]; then
  mkdir -p /app/content/books
  cp -r /app/content-seed/. /app/content/ 2>/dev/null || true
  echo "[entrypoint] Fichiers initiaux copies dans /app/content"
elif [ -d /app/content-seed/books ]; then
  for dir in /app/content-seed/books/*; do
    [ -d "$dir" ] || continue
    slug=$(basename "$dir")
    mkdir -p "/app/content/books/$slug"
    for pdf in "$dir"/*.pdf; do
      [ -f "$pdf" ] || continue
      fname=$(basename "$pdf")
      target="/app/content/books/$slug/$fname"
      if [ ! -f "$target" ]; then
        cp "$pdf" "$target"
      fi
    done
  done
fi
# The Persian scientific edition is versioned; refresh only its record and content in persistent volumes.
node /app/scripts/synchroniser-saboon-sard-sonati-fa.mjs
# L'édition étendue des peelings remplace aussi les anciens fichiers persistants du titre.
node /app/scripts/synchroniser-piling-asidi-fa.mjs
exec node server.js
