#!/bin/sh
# Premier demarrage : si les volumes sont vides , on installe les donnees de demo.
set -e
if [ ! -f /app/data/books.json ]; then
  cp -r /app/data-seed/. /app/data/
  echo "[entrypoint] Donnees initiales copiees dans /app/data"
fi
if [ ! -d /app/content/books ] || [ -z "$(ls -A /app/content/books 2>/dev/null)" ]; then
  mkdir -p /app/content/books
  cp -r /app/content-seed/. /app/content/ 2>/dev/null || true
  echo "[entrypoint] Fichiers de demo copies dans /app/content"
fi
exec node server.js
