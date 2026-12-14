# Vercel Deployment & Pitfalls

## Contents
- [Vercel setup](#vercel-setup)
- [Environment variables](#environment-variables)
- [Unifying frontend + backend on one deployment](#unifying-frontend--backend-on-one-deployment)
- [Runtime choices](#runtime-choices)
- [Pitfall catalog](#pitfall-catalog)

## Vercel setup

Import the repo — Vercel auto-detects Next.js; framework preset, build command (`next build`), and output need no config for the standard case. Defaults worth setting deliberately:

- **Preview deployments** per PR are the migration's safety net — verify each Phase 2 PR on its preview URL before merge.
- Static-export apps (`output: 'export'`) also deploy fine (served as static files), so Phase 1 can ship to Vercel immediately; removing `export` later just switches the deployment mode.
- Custom domains, redirects from the old hosting, and `vercel.json` rewrites only if next.config `redirects()`/`rewrites()` can't express them (prefer next.config — it travels with the repo).
- Monorepo (frontend was one of several packages): set the project's Root Directory to the app folder; Vercel builds only affected projects with turborepo/workspaces detection.

## Environment variables

- Client-exposed: must be prefixed `NEXT_PUBLIC_` and are **inlined at build time** — changing them requires a redeploy, and they are visible to anyone; never a secret.
- Server-only: no prefix; available in server components, route handlers, actions at runtime.
- Set per-environment values in Vercel (Production / Preview / Development); `vercel env pull` syncs a local `.env.local`.
- Migration audit: every former `VITE_*` var was public by definition — check nothing secret was riding in the client bundle, and demote anything that only server code needs now.

## Unifying frontend + backend on one deployment

The pattern for retiring a separate backend service:

1. Inventory endpoints; classify: called only by this frontend → server action or route handler; called by third parties/mobile → route handler with stable path.
2. Port shared logic (db clients, validation) into `lib/` or `server/` modules imported by handlers — not into components.
3. Database connections: serverless functions multiply connections — use a pooled driver (Neon/Supabase poolers, Prisma Accelerate, or the provider's serverless driver) rather than raw long-lived pools.
4. Cut over per-endpoint with rewrites: `rewrites()` can proxy `/api/legacy/*` to the old backend during transition, so the frontend never needs a big-bang switch.
5. Kill CORS config, move tokens to httpOnly cookies, and delete the old service when the rewrite list is empty.

## Runtime choices

- Node runtime (default): full Node APIs — right default for DB access and SDKs.
- Edge runtime: opt-in per route; fast cold starts, limited APIs — use for lightweight personalization/redirect logic, not for heavy SDKs. `proxy.ts` (the Next 16 replacement for `middleware.ts`) always runs on Node.js; only the deprecated `middleware.ts` can still run on edge.
- Function limits (duration/memory) vary by plan and change over time — check Vercel's current limits docs rather than relying on remembered numbers. Long-running work (report generation, imports) belongs in background jobs (queue + cron route handler), not a request.

## Pitfall catalog

| Symptom | Cause → Fix |
|---|---|
| `window is not defined` at build/render | Browser API in server-rendered path → `useEffect`, `typeof window` guard, or `dynamic(…, {ssr: false})` |
| Hydration mismatch warnings | Nondeterministic render (dates, random, locale), browser-conditional markup, invalid HTML nesting → make first render deterministic |
| Env var undefined in browser | Missing `NEXT_PUBLIC_` prefix, or changed without redeploy (inlined at build) |
| Images 404 after migration | Absolute `/public` import paths kept, or `<Image>` with `output: 'export'` without `images.unoptimized: true` |
| Styles flash/unstyled in dev only | Global CSS imported outside layout/page entry → import in `app/layout` |
| API route works locally, 504 on Vercel | Exceeds function duration (long work) → background job; or unpooled DB connections exhausting limits |
| Cookies/auth broke after unification | Cross-origin assumptions (CORS, SameSite=None) no longer apply → same-origin cookie settings, drop CORS layer |
| `useSearchParams`/`usePathname` build error | Used in a server component, or missing `<Suspense>` boundary during static generation → move to client component / wrap in Suspense |
| Slow builds after leaving Vite | Expected delta is small with Turbopack (16.5 made cold builds notably faster); big regressions usually mean huge client bundles — check `'use client'` creep with `next build --analyze` (16.5+) |
| `next build` fails: webpack config found | Next 16 builds with Turbopack and refuses a custom `webpack()` config (often added by a plugin) → move it to `turbopack` options, or build with `--webpack` |
| `next lint` not found / lint no longer runs in build | Removed in Next 16 → ESLint CLI with flat `eslint.config.mjs` + `eslint-config-next`, or Biome; add a separate CI lint step |
| `<Image>` 400s or blurry after adopting `next/image` | Next 16 defaults: `qualities: [75]`, local `src` with a query string needs `images.localPatterns` (`search`), local-IP sources blocked → list qualities/patterns in next.config |
| Edge-runtime error in `proxy.ts` | Proxy is Node.js-only → keep edge logic in `middleware.ts` (deprecated) or move it to Node |
| No route sizes in `next build` output | Removed in Next 16 → `next build --analyze` (16.5+), Lighthouse, Vercel Analytics |
| React Router links full-page reload during coexistence | Mixed `next/link` vs `react-router` `<Link>` across the boundary → keep each router's links within its own territory until cutover |
