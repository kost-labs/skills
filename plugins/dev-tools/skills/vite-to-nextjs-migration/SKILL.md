---
name: vite-to-nextjs-migration
description: >-
  Migrate React/Vite (and other CRA-style SPA) projects to Next.js App Router
  for deployment on Vercel, then adopt Next.js features incrementally. Use
  this skill whenever the user wants to convert, port, or migrate a Vite or
  create-react-app project to Next.js; unify a separate frontend and backend
  onto one Next.js/Vercel deployment; move React Router routes to the App
  Router; fix SSR errors ("window is not defined", hydration mismatches) in a
  freshly migrated app; or asks how a Vite concept (env vars, import.meta,
  static assets, index.html) maps to Next.js. Trigger it for any "Vite to
  Next", "convert to Next.js", or "get this running on Vercel as one app"
  request.
---

# Vite → Next.js Migration

Current target: **Next.js 16.5+** (16.5.1 is the latest stable as of 2026-12-14; App Router, Turbopack default for `dev` and `build`). The winning strategy — and the official one — is two distinct phases: first get the app running inside Next.js *unchanged*, as a client-only SPA behind an optional catch-all route; only then adopt Next.js features incrementally (router, server components, images, API routes). Teams that try to do both at once produce huge diffs, hydration bugs, and stalled migrations.

## How to use this skill

| Task | Reference file |
|---|---|
| Phase 1: the mechanical SPA-shell conversion, step by step | `references/spa-shell-conversion.md` |
| Phase 2: React Router → App Router, data fetching, server features, optimizations | `references/incremental-adoption.md` |
| Vercel deployment, env vars, backend unification, common SSR/hydration errors | `references/vercel-and-pitfalls.md` |

## The two-phase strategy

**Phase 1 — SPA shell (one sitting, no behavior change):** install `next`, add `next.config.mjs` (`output: 'export'` initially), convert `index.html` → `app/layout.tsx`, mount the entire existing `<App/>` under `app/[[...slug]]/page.tsx` via a client component with `dynamic(() => import('../../App'), {ssr: false})`, fix env prefixes and image imports, swap package scripts, delete Vite artifacts. The app runs identically; the diff is small and reviewable. Full recipe in the reference.

**Phase 2 — incremental adoption (many small PRs):** remove `output: 'export'` when server features are wanted, migrate routes one at a time from React Router to file-system routes, push data fetching serverward where it pays, adopt `next/image`/`next/font`, move backend endpoints into route handlers or server actions. Each step ships independently.

## Requirements to check first

Next.js 16 needs **Node.js ≥ 20.9** and, for TypeScript projects, **TypeScript ≥ 5.1**. The App Router uses React 19.2+ features, and the official upgrade path installs `react@latest react-dom@latest` (plus `@types/react` and `@types/react-dom`) together with `next`. A Vite app still on React 18 should upgrade `react`, `react-dom` and the `@types/react*` packages in the same install as `next` — budget for React 19 breaking changes in the legacy tree before Phase 1 can be called "no behavior change". Pin to the latest 16.x patch; Next.js ships scheduled security releases.

## Decisions to make before starting (ask if unknown)

1. **Does the app need a server?** Pure static SPA → keep `output: 'export'` and Phase 1 may be the end state. Auth, DB, API consolidation (the usual reason to move to Vercel) → plan Phase 2 with a server.
2. **Router surface area.** Count React Router routes, loaders, guards. A handful → migrate to App Router early (biggest payoff). Deeply nested/dynamic routing → stay SPA-shell longer; it's a valid steady state.
3. **What breaks under SSR.** Inventory browser-API usage at module scope (window, localStorage, canvas/WebGL libs) — these dictate where `'use client'` and `ssr: false` boundaries land in Phase 2.
4. **Existing backend.** Separate Express/Fastify/serverless backend being absorbed? Map endpoints → route handlers (`app/api/*/route.ts`) or server actions before touching code; CORS and cookie behavior change when frontend and API share an origin.

## Conventions for the converted repo

- TypeScript config per the official migration tweaks (jsx `react-jsx`, `plugins: [{"name": "next"}]`, `.next`/`next-env.d.ts` gitignored) — exact list in the reference.
- Env vars: `VITE_*` → `NEXT_PUBLIC_*` for client-exposed; everything else server-only *by default* — audit what actually needs client exposure while renaming; secrets accidentally shipped in Vite bundles are a common find.
- Turbopack handles `import.meta.env.MODE/DEV/PROD/BASE_URL/SSR` and `import.meta.glob` natively; `?raw`/`?url` imports need a `turbopack.rules` entry (recipe in reference).
- Keep `<img>` tags during Phase 1 (imports become objects: use `logo.src`); adopt `next/image` deliberately in Phase 2, not during the mechanical pass.
- Linting: `next lint` and the next.config `eslint` option are removed, and `next build` no longer lints. Point the old Vite `lint` script at the ESLint CLI with a flat `eslint.config.mjs` using `eslint-config-next`, or at Biome.
- Request interception: the Next 16 file is `proxy.ts` exporting `proxy` (Node.js runtime only). `middleware.ts` is deprecated and remains only for logic that must stay on the edge runtime.
- One migration PR = one concern. The Phase 1 PR contains zero feature changes — this is what makes review and rollback tractable.

## Verification per phase

Phase 1 done when: `next build` succeeds (it no longer prints per-route sizes; use `next build --analyze` on 16.5+ for a bundle report), every existing route loads and behaves identically (client-side routing still owned by React Router), no console hydration warnings, bundle serves from `next start` or static export. Phase 2 steps each done when: the migrated route/feature works AND the old path is deleted — parallel implementations left "temporarily" become permanent.
