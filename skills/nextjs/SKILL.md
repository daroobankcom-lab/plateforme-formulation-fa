---
name: nextjs
description: Next.js (App Router) best practices for this repository — Server/Client Components, routing, dynamic rendering, metadata, config and production build. Use when creating or modifying pages, layouts, route handlers, server actions or next.config.ts. Source — github.com/vercel/next.js (MIT).
---

# Next.js — guide de référence pour ce dépôt

**Source :** [vercel/next.js](https://github.com/vercel/next.js) — licence MIT — « The React Framework ».
Documentation officielle : https://nextjs.org/docs

Ce dépôt utilise **Next.js 16.4 (App Router) + React 19 + TypeScript**. Le site ne contient pas de
base de données : les données sont dans `data/*.json` et lues côté serveur via `lib/`.

## 1. Règles de base

- **Par défaut, un composant est un Server Component.** Ajouter `"use client"` seulement si le
  composant utilise un état (`useState`), des effets (`useEffect`), des gestionnaires d'événements
  ou des API du navigateur. Garder la frontière client aussi basse que possible dans l'arbre.
- **Ne jamais passer de secrets** (variables sans `NEXT_PUBLIC_`) à un Client Component.
  Seules les variables `NEXT_PUBLIC_*` sont exposées au navigateur (ex. `NEXT_PUBLIC_SITE_URL`).
- **`params` et `searchParams` sont asynchrones** (Next 15+) : toujours `const { slug } = await params;`
  comme dans `app/blog/[slug]/page.tsx`.
- **Pages dynamiques** : les pages qui lisent des cookies, l'état d'authentification ou des
  fichiers JSON modifiables utilisent `export const dynamic = "force-dynamic";` (voir `app/admin/**`,
  `app/blog/[slug]/page.tsx`). Les pages marketing statiques restent prérendues (`○` au build).
- **Metadata** : utiliser l'export `metadata` ou `generateMetadata` (pas de `<title>` manuel).
- **Server Actions** : `app/admin/actions.ts` et `app/contact/actions.ts`. Valider et autoriser
  **à l'intérieur** de chaque action (vérifier le cookie admin), ne pas se fier au client.
- **Route Handlers** (`app/api/**/route.ts`) : retourner `NextResponse`/`Response`, définir les
  cookies via `res.cookies.set(...)` avec `httpOnly`, `sameSite: "lax"`, `secure` en production.

## 2. Structure à respecter

| Fichier | Rôle |
|---|---|
| `app/layout.tsx` | Racine : `<html lang="fa" dir="rtl">`, polices, Header/Footer |
| `app/<route>/page.tsx` | Page de la route |
| `app/<route>/layout.tsx` | Layout imbriqué (ex. `admin/(protected)/layout.tsx` protège le groupe) |
| `app/api/**/route.ts` | Endpoints HTTP |
| `next.config.ts` | `output: "standalone"` uniquement quand `DOCKER_BUILD=1` ; `images.unoptimized` |

Les parenthèses (`(protected)`) sont des **groupes de routes** : elles n'apparaissent pas dans l'URL.

## 3. Pièges fréquents

- **Hydratation** : ne pas lire `window`, `Date.now()` ou `Math.random()` pendant le rendu d'un
  Server Component partagé avec un Client Component sans précaution.
- **Imports serveur dans du client** : `node:crypto`, `fs`, `lib/auth.ts` ne doivent jamais
  être importés depuis un fichier `"use client"`.
- **Images** : `images.unoptimized` est activé ici ; utiliser `<img alt="…">` avec un texte alternatif
  pertinent (vérifier `app/page.tsx`, `components/BookCover.tsx`).
- **Liens** : utiliser `next/link` pour la navigation interne.

## 4. Vérifications avant livraison

```bash
npx tsc --noEmit        # types
npm run build           # compilation + liste des routes (○ statique / ƒ dynamique)
npm run dev             # tester visuellement, y compris en RTL
```

Un changement qui fait passer une page de `○` à `ƒ` doit être justifié (cookies, données dynamiques).

## 5. Mise à jour du skill

```bash
curl -sL https://codeload.github.com/vercel/next.js/tar.gz/refs/heads/canary | tar xz --strip-components=1 -C /tmp/nextjs-src
# Relire docs/app/ puis mettre à jour ce SKILL.md — ne pas copier le monorepo dans le dépôt.
```

Le monorepo complet est volumineux : ce dossier ne contient qu'un guide synthétique, pas le code source de Next.js.
