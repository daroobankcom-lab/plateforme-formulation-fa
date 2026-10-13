---
name: helmet
description: HTTP security headers (Content-Security-Policy, HSTS, X-Frame-Options, Referrer-Policy, etc.) for web apps — how to apply Helmet's defaults and configure them for this Next.js site. Use when hardening HTTP responses, configuring CSP, or reviewing security headers. Source — github.com/helmetjs/helmet (MIT).
---

# Helmet — en-têtes HTTP de sécurité

**Source :** [helmetjs/helmet](https://github.com/helmetjs/helmet) — licence MIT — « Help secure Express apps with various HTTP headers ».
Documentation : https://helmetjs.github.io/ (et https://helmetjs.org/)

## 1. Principe

Helmet **définit des en-têtes HTTP de réponse** qui protègent le navigateur : CSP (anti-XSS),
HSTS (HTTPS forcé), anti-clickjacking, politique de referrer, etc. Par défaut il en pose **13**.

```js
import helmet from "helmet";
app.use(helmet());                 // Express : active les défauts
app.use(helmet({ contentSecurityPolicy: false })); // désactiver un en-tête précis
```

## 2. Point d'attention : ce site n'est pas Express

Helmet est un **middleware Express/Node**. Ce dépôt est une application **Next.js** (sans serveur
Express). Il faut donc **reproduire les mêmes en-têtes** par l'une des deux voies suivantes :

1. **`next.config.ts` → `headers()`** (recommandé : en-têtes statiques pour toutes les routes) ;
2. **`middleware.ts`** (si une valeur dépend de la requête, ex. nonce CSP).

Un état des lieux : **aucun en-tête de sécurité n'est configuré aujourd'hui** dans `next.config.ts`
ni dans un middleware. C'est le principal écart à corriger.

## 3. Modèle de configuration pour `next.config.ts`

```ts
const securityHeaders = [
  { key: "X-Content-Type-Options", value: "nosniff" },            // Helmet : noSniff
  { key: "X-Frame-Options", value: "SAMEORIGIN" },                // Helmet : frameguard
  { key: "Referrer-Policy", value: "no-referrer" },               // Helmet : referrerPolicy
  { key: "Strict-Transport-Security", value: "max-age=31536000; includeSubDomains" }, // HSTS (HTTPS seul)
  { key: "X-DNS-Prefetch-Control", value: "off" },                // Helmet : dnsPrefetchControl
  { key: "Cross-Origin-Opener-Policy", value: "same-origin" },    // Helmet : crossOriginOpenerPolicy
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
];

const nextConfig: NextConfig = {
  // … configuration existante …
  async headers() {
    return [{ source: "/:path*", headers: securityHeaders }];
  },
};
```

> ⚠️ **HSTS** : n'activer `Strict-Transport-Security` qu'une fois le domaine HTTPS en production
> (`NEXT_PUBLIC_SITE_URL` déjà prévu dans `.env.example`). Un `max-age` élevé est difficile à annuler.

## 4. Content-Security-Policy — à tester avant d'activer

La CSP par défaut de Helmet bloque les scripts et styles inline. Ce site utilise **beaucoup de styles
inline** (`style={{ … }}`, plus de 370 occurrences) et Next.js injecte ses propres scripts. Procédure :

1. Commencer en **`Content-Security-Policy-Report-Only`** pour observer les violations sans rien bloquer.
2. Autoriser le nécessaire : `default-src 'self'`, `img-src 'self' data:`, `font-src 'self'`
   (Vazirmatn est servie localement par `@fontsource`), `style-src 'self' 'unsafe-inline'` tant que
   les styles inline existent, `script-src 'self'` (+ nonce si possible), `frame-ancestors 'none'`,
   `object-src 'none'`, `base-uri 'self'`, `form-action 'self'`.
3. Passer en mode bloquant une fois les rapports propres.

## 5. Vérification

```bash
npm run build && npm run start
curl -sI http://localhost:3000 | grep -i -E "content-security|strict-transport|x-frame|referrer|nosniff"
```

Vérifier aussi dans les outils développeur (onglet Réseau et Console) qu'aucune ressource légitime n'est bloquée
(Vazirmatn, images `public/images`, téléchargements protégés).
