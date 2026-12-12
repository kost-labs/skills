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
- Edge runtime: opt-in per route; fast cold starts, limited APIs — use for lightweight personalization/redirect logic, not for heavy SDKs.
- Function limits (duration/memory) vary by plan; long-running work (report generation, imports) belongs in background jobs (queue + cron route handler), not a request.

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
| Slow builds after leaving Vite | Expected delta is small with Turbopack; big regressions usually mean huge client bundles — check `'use client'` creep pulling everything clientside |
| React Router links full-page reload during coexistence | Mixed `next/link` vs `react-router` `<Link>` across the boundary → keep each router's links within its own territory until cutover |
