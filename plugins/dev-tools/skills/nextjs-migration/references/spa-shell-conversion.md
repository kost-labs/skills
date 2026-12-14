# Phase 1: SPA-Shell Conversion (Vite → Next.js)

Condensed from the official Next.js migration guide (targets Next 16.x). Goal: identical behavior, minimal diff, one PR.

## Steps

1. **Install**: `npm install next@latest`
2. **next.config.mjs** at repo root:
   ```js
   /** @type {import('next').NextConfig} */
   const nextConfig = {
     output: 'export',      // pure SPA for now; remove when adopting server features
     distDir: './dist',     // optional: keep Vite's output dir expectations
     // basePath: '/sub',   // if Vite had a custom base
   }
   export default nextConfig
   ```
3. **tsconfig.json** (TS projects): remove the `tsconfig.node.json` project reference; include `./dist/types/**/*.ts` and `./next-env.d.ts`; exclude `./node_modules`; set `"jsx": "react-jsx"`, `"esModuleInterop": true`, `"allowJs": true`, `"forceConsistentCasingInFileNames": true`, `"incremental": true`; add `"plugins": [{"name": "next"}]` to compilerOptions.
4. **Root layout** — convert `index.html` → `app/layout.tsx`:
   ```tsx
   import type {Metadata} from 'next'

   export const metadata: Metadata = {title: 'My App', description: '…'}

   export default function RootLayout({children}: {children: React.ReactNode}) {
     return (
       <html lang="en">
         <body><div id="root">{children}</div></body>
       </html>
     )
   }
   ```
   Charset/viewport metas are automatic. `favicon.ico`, `icon.png`, `robots.txt` dropped into `app/` are auto-wired — delete their `<link>` tags. Whatever `<head>` remains goes through the Metadata API, not raw tags.
5. **Entrypoint** — optional catch-all so all routes hit one page (React Router keeps owning routing):
   ```tsx
   // app/[[...slug]]/page.tsx  (Server Component)
   import '../../index.css'
   import {ClientOnly} from './client'

   export function generateStaticParams() { return [{slug: ['']}] }
   export default function Page() { return <ClientOnly /> }
   ```
   ```tsx
   // app/[[...slug]]/client.tsx
   'use client'
   import dynamic from 'next/dynamic'
   const App = dynamic(() => import('../../App'), {ssr: false})
   export function ClientOnly() { return <App /> }
   ```
   `ssr: false` is the crucial part — the whole legacy tree renders client-only, so nothing in it needs SSR-safety yet.
6. **Static images**: imports now return objects, not URL strings. `<img src={logo}>` → `<img src={logo.src}>`; absolute `/public` imports → relative (`import logo from '../public/logo.png'`). Ignore interim TS errors on `.src`; they resolve once next-env types generate. Do NOT convert to `<Image>` yet.
7. **Env vars**: rename `VITE_*` → `NEXT_PUBLIC_*` (client-exposed only — audit each; server-only values lose the prefix entirely and move out of client code later). Turbopack supports `import.meta.env.MODE/DEV/PROD/BASE_URL/SSR` as-is; `import.meta.glob` works; `?raw`/`?url` need config:
   ```ts
   // next.config.ts
   turbopack: {rules: {'*': {condition: {query: '?raw'}, type: 'text'}}}
   ```
8. **Scripts + gitignore**:
   ```json
   "scripts": {"dev": "next dev", "build": "next build", "start": "next start"}
   ```
   gitignore: `.next`, `next-env.d.ts` (keep `dist` if using distDir export).
9. **Verify**: `npm run dev` → app identical at :3000; `npm run build` clean.
10. **Clean up**: delete `main.tsx`, `index.html`, `vite-env.d.ts`, `tsconfig.node.json`, `vite.config.ts`; uninstall vite + plugins.

## Notes

- CSS: global CSS imports work in the entry page/layout; CSS Modules work unchanged; Tailwind needs its PostCSS config carried over (works as-is with Next).
- Proxy/dev-server tricks from `vite.config` (server.proxy) map to Next `rewrites()` in next.config — port them in this phase only if the app can't run without them.
- SVG-as-component (vite-plugin-svgr) → `@svgr/webpack`/Turbopack rule, or inline the handful of SVGs — decide per count.
- If the app used `import.meta.env` heavily in shared modules, a small `env.ts` shim keeps the diff contained.
