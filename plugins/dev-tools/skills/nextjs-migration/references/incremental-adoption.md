# Phase 2: Incremental Adoption

Each section = one or more independent PRs. Order by payoff for the app at hand; the sequence below is the usual one.

## Contents
- [Unlock the server](#unlock-the-server)
- [React Router → App Router](#react-router--app-router)
- [Data fetching serverward](#data-fetching-serverward)
- [Server/client component discipline](#serverclient-component-discipline)
- [API routes & server actions](#api-routes--server-actions)
- [Optimizations](#optimizations)

## Unlock the server

Remove `output: 'export'` (and `distDir` if set) once anything needs a server: route handlers, server actions, SSR pages, `next/image` optimization, middleware/proxy. This is a one-line change but flips deployment expectations — do it as its own PR with a Vercel preview.

## React Router → App Router

Migrate leaf-first, route by route; both routers coexist during the transition (App Router owns anything outside the catch-all; React Router keeps owning what's under it).

| React Router | App Router |
|---|---|
| `<Route path="/about">` | `app/about/page.tsx` |
| `<Route path="/docs/:id">` | `app/docs/[id]/page.tsx` (params via props) |
| Nested routes + `<Outlet/>` | Nested folders + `layout.tsx` |
| `useNavigate()` / `<Link>` | `useRouter()` (from `next/navigation`) / `next/link` |
| `useParams()` / `useSearchParams()` | `params` prop / `useSearchParams()` from `next/navigation` |
| Loaders | Server component data fetching (just `await` in the component) |
| Route guards | `layout.tsx` checks + `redirect()`, or middleware/proxy for auth walls |
| `<Navigate to>` | `redirect()` (server) / `router.replace()` (client) |

Per-route recipe: create the file-system route → move the component → replace router hooks with Next equivalents → delete the React Router route entry → shrink the catch-all's territory. When the last route moves, delete React Router, the catch-all directory, and the `ClientOnly` shim.

Gotcha: `next/navigation` hooks only work in client components; in server components use the `params`/`searchParams` props instead.

## Data fetching serverward

The migration's actual performance win. Pattern-by-pattern:

- `useEffect`+fetch-on-mount → `await fetch()` (or direct DB/SDK call) in the server component; pass data down as props. Kills the request waterfall and the loading spinner.
- Loading states → `loading.tsx` per route segment (streaming/Suspense) instead of hand-rolled spinners.
- SWR/React Query → keep for genuinely client-interactive data (polling, optimistic updates); remove for load-once data that moved serverside.
- Caching: Next 15+/16 defaults to *uncached* fetch; opt in deliberately (`fetch(url, {next: {revalidate: 3600}})` or `'use cache'` where enabled). Don't assume the old aggressive caching defaults from Next 13/14 articles.

## Server/client component discipline

Default everything to server; add `'use client'` only where needed: state/effects, event handlers, browser APIs, context providers. Rules that prevent the common messes:

- Push `'use client'` to the *leaves*. A client component can't import a server component (but can receive one as `children`/props) — provider wrappers go in a small client file that takes `children`.
- Browser-only libraries (charts, maps, editors): `dynamic(() => import('./Chart'), {ssr: false})` from a client component.
- `window is not defined` = module-scope browser API in something now server-rendered → move into `useEffect`, guard with `typeof window !== 'undefined'`, or `ssr: false` the subtree.
- Hydration mismatch = server HTML ≠ first client render → causes: `Date.now()`/locale formatting/random values during render, browser-conditional rendering, invalid HTML nesting. Fix the nondeterminism; `suppressHydrationWarning` only for genuinely unavoidable cases (timestamps).

## API routes & server actions

Absorbing a separate backend (the unify-on-Vercel move):

- REST endpoints → route handlers: `app/api/users/route.ts` exporting `GET/POST/…` using web-standard `Request`/`Response`. Express middleware chains → per-handler helpers or `middleware`/proxy file.
- Form submissions and mutations called only by this app → server actions (`'use server'`) — skip the HTTP layer entirely, get progressive enhancement.
- Keep route handlers (not actions) for anything external clients call.
- Same-origin now: drop CORS config; move auth from Authorization headers to httpOnly cookies where sensible.
- Vercel constraint: handlers run as serverless/edge functions — no long-lived processes, websockets, or in-memory state across requests; background/long work goes to queues or cron (Vercel Cron hits a route handler on schedule).

## Optimizations

After routing/data settle: `next/image` for real images (needs the server or a custom loader; measure CLS wins), `next/font` for self-hosted fonts (removes external font requests and FOIT), `<Script>` with strategy for third-party scripts, `generateMetadata` per route for SEO, and route-level `error.tsx`/`not-found.tsx`. Each is small and independent — good "while I'm in there" PRs, bad reasons to delay the router migration.
