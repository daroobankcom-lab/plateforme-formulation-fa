# Image de production — sortie autonome Next.js (standalone)
FROM node:22-alpine AS deps
WORKDIR /app
# مرورگر runtime از apk می‌آید (مرحلهٔ run) — دانلودِ کرومِ puppeteer در
# زمان نصب بسته‌ها لازم نیست (سبک‌تر و سریع‌تر).
ENV PUPPETEER_SKIP_DOWNLOAD=1
COPY package.json package-lock.json* ./
# Retries et timeouts generosos : les coupures reseau passageres
# (ECONNRESET) re-eclatent seules au lieu de tuer le build.
RUN npm config set fetch-retries 8 \
    && npm config set fetch-retry-mintimeout 20000 \
    && npm config set fetch-retry-maxtimeout 120000 \
    && npm config set fetch-timeout 600000 \
    && npm install --no-audit --no-fund

FROM node:22-alpine AS build
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
ENV NEXT_TELEMETRY_DISABLED=1
ENV DOCKER_BUILD=1
RUN npm run build

FROM node:22-alpine AS run
WORKDIR /app
ENV NODE_ENV=production
ENV NEXT_TELEMETRY_DISABLED=1
# مرورگر headless برای تولید PDF فاکتور مشتری (lib/facture-pdf.ts) —
# همان کرومِ Alpine که اسکریپت‌های PDF دانشنامه هم استفاده می‌کنند.
ENV PUPPETEER_SKIP_DOWNLOAD=1
ENV CHROME_EXECUTABLE_PATH=/usr/bin/chromium-browser
RUN apk add --no-cache chromium
COPY --from=build /app/.next/standalone ./
COPY --from=build /app/.next/static ./.next/static
COPY --from=build /app/public ./public
# Jeux de donnees initiaux (copiés au premier demarrage si le volume est vide)
COPY --from=build /app/data ./data-seed
COPY --from=build /app/content ./content-seed
COPY docker/entrypoint.sh /entrypoint.sh
# Outil de migration data/*.json → PostgreSQL (à usage unique, voir le script).
COPY --from=build /app/scripts/migrer-json-vers-pg.mjs /app/scripts/migrer-json-vers-pg.mjs
# Synchronisation ciblée de l'édition officielle du savon persan dans les volumes persistants.
COPY --from=build /app/scripts/synchroniser-saboon-sard-sonati-fa.mjs /app/scripts/synchroniser-saboon-sard-sonati-fa.mjs
# Synchronisation ciblée de l'édition étendue des peelings acides (PDF canonique + catalogue).
COPY --from=build /app/scripts/synchroniser-piling-asidi-fa.mjs /app/scripts/synchroniser-piling-asidi-fa.mjs
# Chargement de l'encyclopédie (data/encyclopedie/*.json → kgb_*, idempotent) :
# à relancer après chaque ajout de contenu.
COPY --from=build /app/scripts/charger-encyclopedie.mjs /app/scripts/charger-encyclopedie.mjs
# Git sous Windows peut convertir le script en CRLF : Alpine attend un shebang LF.
RUN sed -i 's/\r$//' /entrypoint.sh \
    && sed -i 's/\r$//' /app/scripts/migrer-json-vers-pg.mjs \
    && sed -i 's/\r$//' /app/scripts/synchroniser-saboon-sard-sonati-fa.mjs \
    && sed -i 's/\r$//' /app/scripts/synchroniser-piling-asidi-fa.mjs \
    && sed -i 's/\r$//' /app/scripts/charger-encyclopedie.mjs \
    && chmod +x /entrypoint.sh \
    && mkdir -p /app/data /app/content

# --- Securite : execution sans les droits root (audit 2026-10) -------------
# Un processus root dans le conteneur donnait a un attaquant ayant reussi a
# executer du code un acces total au conteneur et aux volumes montes
# (data/ = comptes, achats ; content/ = livres). On cree un utilisateur
# dedie et on lui donne la propriete des repertoires de travail.
RUN addgroup -g 10001 -S nodejs \
    && adduser -u 10001 -S nodejs -G nodejs \
    && chown -R nodejs:nodejs /app /entrypoint.sh
USER nodejs

EXPOSE 3000
ENTRYPOINT ["/entrypoint.sh"]
