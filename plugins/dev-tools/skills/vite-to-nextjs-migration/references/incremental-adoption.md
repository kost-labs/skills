# Phase 2: Incremental Adoption

Each section = one or more independent PRs. Order by payoff for the app at hand; the sequence below is the usual one.

## Contents
- [Unlock the server](#unlock-the-server)
- [React Router → App Router](#react-router--app-router)
- [Data fetching serverward](#data-fetching-serverward)
- [Server/client component discipline](#serverclient-component-discipline)
- [API routes & server actions](#api-routes--server-actions)
- [Proxy (formerly middleware)](#proxy-formerly-middleware)
- [Optimizations](#optimizations)

## Unlock the server

Remove `output: 'export'` (and `distDir` if set) once anything needs a server: route handlers, server actions, SSR pages, `next/image` optimization, `proxy.ts`, `'use cache'`. This is a one-line change but flips deployment expectations — do it as its own PR with a Vercel preview.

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
| Route guards | `layout.tsx` checks + `redirect()`, or `proxy.ts` for auth walls (redirect before render) |
| `<Navigate to>` | `redirect()` (server) / `router.replace()` (client) |

Per-route recipe: create the file-system route → move the component → replace router hooks with Next equivalents → delete the React Router route entry → shrink the catch-all's territory. When the last route moves, delete React Router, the catch-all directory, and the `ClientOnly` shim.

Gotcha: `next/navigation` hooks only work in client components; in server components use the `params`/`searchParams` props instead.

## Data fetching serverward

The migration's actual performance win. Pattern-by-pattern:

- `useEffect`+fetch-on-mount → `await fetch()` (or direct DB/SDK call) in the server component; pass data down as props. Kills the request waterfall and the loading spinner.
- Loading states → `loading.tsx` per route segment (streaming/Suspense) instead of hand-rolled spinners.
- SWR/React Query → keep for genuinely client-interactive data (polling, optimistic updates); remove for load-once data that moved serverside.
- Caching: Next 15+/16 defaults to *uncached* fetch; opt in deliberately. Without Cache Components, use `fetch(url, {next: {revalidate: 3600}})`. `'use cache'` (with `cacheLife`/`cacheTag`) needs the top-level `cacheComponents: true` option in next.config; `experimental.dynamicIO` and `experimental.useCache` were removed in 16. Turning on `cacheComponents` is a model change, not a flag flip — it surfaces build errors for uncached data outside `<Suspense>`, so give it its own PR. Don't assume the old aggressive caching defaults from Next 13/14 articles.
- Invalidation APIs (16): `revalidateTag(tag, profile)` now takes a `cacheLife` profile as its second argument (e.g. `revalidateTag('posts', 'max')`, stale-while-revalidate); the one-argument form is deprecated. In server actions, `updateTag(tag)` expires and refreshes in the same request (read-your-writes), and `refresh()` refreshes the client router. All three come from `next/cache`.
- Shared cache across instances: `'use cache: remote'` stores entries in a platform-provided cache handler (network round trip, typically platform fees); since 16.5 its entries can carry over across deployments when the function's code, dependencies and read env values are unchanged.

## Server/client component discipline

Default everything to server; add `'use client'` only where needed: state/effects, event handlers, browser APIs, context providers. Rules that prevent the common messes:

- Push `'use client'` to the *leaves*. A client component can't import a server component (but can receive one as `children`/props) — provider wrappers go in a small client file that takes `children`.
- Browser-only libraries (charts, maps, editors): `dynamic(() => import('./Chart'), {ssr: false})` from a client component.
- `window is not defined` = module-scope browser API in something now server-rendered → move into `useEffect`, guard with `typeof window !== 'undefined'`, or `ssr: false` the subtree.
- Hydration mismatch = server HTML ≠ first client render → causes: `Date.now()`/locale formatting/random values during render, browser-conditional rendering, invalid HTML nesting. Fix the nondeterminism; `suppressHydrationWarning` only for genuinely unavoidable cases (timestamps).

## API routes & server actions

Absorbing a separate backend (the unify-on-Vercel move):

- REST endpoints → route handlers: `app/api/users/route.ts` exporting `GET/POST/…` using web-standard `Request`/`Response`. Express middleware chains → per-handler helpers, or `proxy.ts` (exporting `proxy`) for cross-cutting request logic such as auth redirects and rewrites.
- Form submissions and mutations called only by this app → server actions (`'use server'`) — skip the HTTP layer entirely, get progressive enhancement.
- Keep route handlers (not actions) for anything external clients call.
- Same-origin now: drop CORS config; move auth from Authorization headers to httpOnly cookies where sensible.
- Vercel constraint: handlers run as serverless/edge functions — no long-lived processes, websockets, or in-memory state across requests; background/long work goes to queues or cron (Vercel Cron hits a route handler on schedule). Check Vercel's current function limits and features before committing to a design; they change by plan and over time.

## Proxy (formerly middleware)

Next.js 16 renamed the `middleware` file convention to `proxy`: the file is `proxy.ts` (or `.js`) at the same level as `app/` (project root, or `src/`), exporting one function, named `proxy` (recommended) or default. `middleware.ts` and the `middleware` export are deprecated, and config flags were renamed too (e.g. `skipMiddlewareUrlNormalize` → `skipProxyUrlNormalize`). Proxy runs on the Node.js runtime only and the runtime can't be configured — logic that must stay on the edge runtime stays in `middleware.ts` for now; don't blindly rename edge middleware. Proxy does not apply directive transforms, so `'use cache'` has no effect there, and it is not supported with `output: 'export'`. Without a `matcher` it runs on every request, static assets included. A Vite app has no middleware to port, so new request-interception work (auth walls, i18n or request-dependent redirects) goes straight into `proxy.ts`; static redirects and rewrites stay in next.config. Still check auth inside each server action and route handler — proxy coverage is easy to lose when a matcher changes.

## Optimizations

After routing/data settle: `next/image` for real images (needs the server or a custom loader; measure CLS wins — see the Next 16 defaults below), `next/font` for self-hosted fonts (removes external font requests and FOIT), `<Script>` with strategy for third-party scripts, `generateMetadata` per route for SEO, and route-level `error.tsx`/`not-found.tsx`. Each is small and independent — good "while I'm in there" PRs, bad reasons to delay the router migration.

`next/image` defaults changed in Next.js 16; check them when adopting `<Image>`:
- `images.qualities` defaults to `[75]` only; a `quality` prop outside the list is coerced to the nearest allowed value, and direct `/_next/image` requests with other `q` values return 400. List every quality the app uses.
- `images.minimumCacheTTL` defaults to 4 hours (14400 s), up from 60 s.
- Local images with query strings (`/assets/photo?v=1`) need a matching `images.localPatterns` entry with `search`.
- `16` was removed from the default `imageSizes`; `maximumRedirects` defaults to 3; optimizing images from local IPs is blocked unless `dangerouslyAllowLocalIP` is set; `images.domains` is deprecated in favor of `remotePatterns`.

Measuring: `next build` no longer prints `size`/`First Load JS` per route. On 16.5+, `next build --analyze` writes a bundle report from the production build itself (`next analyze --output` does a separate compilation); use Lighthouse or Vercel Analytics for real-user performance.
