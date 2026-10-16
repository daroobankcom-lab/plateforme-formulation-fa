# Image de production — sortie autonome Next.js (standalone)
FROM node:22-alpine AS deps
WORKDIR /app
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
COPY --from=build /app/.next/standalone ./
COPY --from=build /app/.next/static ./.next/static
COPY --from=build /app/public ./public
# Jeux de donnees initiaux (copiés au premier demarrage si le volume est vide)
COPY --from=build /app/data ./data-seed
COPY --from=build /app/content ./content-seed
COPY docker/entrypoint.sh /entrypoint.sh
# Git sous Windows peut convertir le script en CRLF : Alpine attend un shebang LF.
RUN sed -i 's/\r$//' /entrypoint.sh \
    && chmod +x /entrypoint.sh \
    && mkdir -p /app/data /app/content
EXPOSE 3000
ENTRYPOINT ["/entrypoint.sh"]
