# Setup & Configuration

## Contents
- [Scaffolding](#scaffolding)
- [Project structure](#project-structure)
- [docusaurus.config essentials](#docusaurusconfig-essentials)
- [Presets vs plugins vs themes](#presets-vs-plugins-vs-themes)
- [Docs plugin options](#docs-plugin-options)
- [Future flags & Docusaurus Faster](#future-flags--docusaurus-faster)
- [CLI commands](#cli-commands)
- [TypeScript](#typescript)
- [Common build errors](#common-build-errors)

## Scaffolding

```bash
npx create-docusaurus@latest my-site classic --typescript
cd my-site
npm start            # dev server, http://localhost:3000, hot reload
```

Requirements (3.10.2): Node.js ≥ 20.0 (prefer current LTS; Node 18 was dropped in 3.9) and React 18 or 19 (v4 drops React 18). The `classic` template bundles the docs plugin, blog plugin, pages plugin, and the classic theme — it's the right starting point for nearly every project.

## Project structure

```
my-site/
├── blog/                    # blog posts (delete folder + preset entry if unused)
├── docs/                    # the "current" docs version — source of truth
├── src/
│   ├── components/          # custom React components
│   ├── css/custom.css       # global styles + Infima variable overrides
│   └── pages/               # standalone pages (index.tsx = landing page)
├── static/                  # copied verbatim to build output (img/, files, robots.txt)
├── docusaurus.config.ts     # site config
├── sidebars.ts              # sidebar definitions
└── package.json
```

## docusaurus.config essentials

The config can be `.ts`, ESM `.js`, or CJS. Modern canonical form:

```ts
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import {themes as prismThemes} from 'prism-react-renderer';

const config: Config = {
  title: 'My Project',                    // required
  url: 'https://docs.example.com',        // required — protocol + domain, no trailing slash
  baseUrl: '/',                           // required — '/repo-name/' for GitHub project pages
  favicon: 'img/favicon.ico',
  tagline: 'One-line pitch',

  // Fail the build on problems — always set these:
  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  onDuplicateRoutes: 'throw',
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: 'throw',     // default 'warn'; replaces the deprecated top-level option
      onBrokenMarkdownImages: 'throw',    // default already 'throw'
    },
    mermaid: true,                        // with @docusaurus/theme-mermaid
  },

  future: {v4: true, faster: true},       // see below

  i18n: {defaultLocale: 'en', locales: ['en']},

  presets: [
    ['classic', {
      docs: {
        sidebarPath: './sidebars.ts',
        editUrl: 'https://github.com/org/repo/edit/main/',
        showLastUpdateTime: true,
      },
      blog: false,                        // set false if no blog — don't leave a dead section
      theme: {customCss: './src/css/custom.css'},
    } satisfies Preset.Options],
  ],

  themeConfig: {
    // navbar, footer, prism, colorMode, etc. — see theming.md
  } satisfies Preset.ThemeConfig,
};
export default config;
```

Don't use the top-level `onBrokenMarkdownLinks`: it is deprecated since 3.9 and will be removed in v4. The `markdown.hooks` options also accept a callback that returns a fallback URL (or edits the mdast node) to recover from a broken link or image.

Other useful top-level options: `trailingSlash` (pick `false` or `true` explicitly and stay consistent — host-dependent redirects cause SEO trouble), `staticDirectories`, `headTags`, `scripts`, `stylesheets`, `noIndex` (block indexing of staging sites), `storage` (stable top-level option since 3.10, formerly `future.experimental_storage`: `type` and `namespace` for localStorage namespacing when hosting several Docusaurus apps on one domain; `future.v4.siteStorageNamespacing` turns namespacing on by default), `clientModules`.

## Presets vs plugins vs themes

- **Preset** = a bundle of plugins + themes. `@docusaurus/preset-classic` ≈ plugin-content-docs + plugin-content-blog + plugin-content-pages + plugin-sitemap + plugin-google-gtag/analytics + theme-classic + theme-search-algolia.
- **Plugin** = data/behavior (content loading, sitemap, redirects, PWA, ideal-image).
- **Theme** = UI components that render plugin data.

Configure preset-bundled plugins inside the preset options; standalone plugins in the top-level `plugins: []` array. Frequently added plugins:

```ts
plugins: [
  ['@docusaurus/plugin-client-redirects', {redirects: [{from: '/old', to: '/new'}]}],
  '@docusaurus/plugin-ideal-image',          // responsive lazy images
  ['@docusaurus/plugin-pwa', {/* offline docs */}],
],
themes: ['@docusaurus/theme-mermaid', '@docusaurus/theme-live-codeblock'],
```

## Docs plugin options

Most-used options (inside `presets → classic → docs`, or `@docusaurus/plugin-content-docs` for extra instances):

| Option | Purpose |
|---|---|
| `routeBasePath` | URL prefix; `'/'` = docs-only mode (also delete `src/pages/index.*`) |
| `path` | Source folder (default `docs`) |
| `sidebarPath` | Sidebar file |
| `editUrl` | Base for "Edit this page"; can be a function for per-doc URLs |
| `showLastUpdateTime` / `showLastUpdateAuthor` | Reads git history; in CI use `fetch-depth: 0`. The VCS reader is configured by `future.experimental_vcs` (see Future flags) |
| `breadcrumbs` | Default true |
| `include` / `exclude` | Glob filters; files/folders prefixed `_` are partials, excluded by default |
| `numberPrefixParser` | Strips `01-` prefixes from IDs/URLs (default on) — name folders `01-getting-started/` to order without polluting URLs |
| `lastVersion`, `versions`, `onlyIncludeVersions`, `includeCurrentVersion` | Versioning — see versioning-and-i18n.md |

**Docs-only mode**: `routeBasePath: '/'`, `blog: false`, delete `src/pages/index.tsx`, and give the intro doc `slug: /`.

## Future flags & Docusaurus Faster

Since v3.8–3.10, Docusaurus ships v4 changes behind flags. 3.10 is the last 3.x release line, so these flags are the upgrade path. Recommended for all sites:

```bash
npm install @docusaurus/faster
```
```ts
future: {
  v4: true,     // all v4 flags: removeLegacyPostBuildHeadAttribute, useCssCascadeLayers,
                // siteStorageNamespacing, fasterByDefault, mdx1CompatDisabledByDefault
  faster: true, // stable since 3.10 (was experimental_faster): swcJsLoader, swcJsMinimizer,
                // swcHtmlMinimizer, lightningCssMinimizer, rspackBundler, rspackPersistentCache,
                // mdxCrossCompilerCache, ssgWorkerThreads, gitEagerVcs
},
```

`faster: true` enables every `faster` flag. Measure the build-time gain on the site itself; the release notes give no general figure. `gitEagerVcs` switches the Git strategy to the `default-v2` preset, which reads the whole repository history in one `git log` call instead of once per file — a large win for `showLastUpdateTime`/`showLastUpdateAuthor` on big repos, and planned as the v4 default.

`future.experimental_vcs` sets how file creation/last-update info is read: `true` (default preset: `default-v1`, or `default-v2` with `gitEagerVcs`), `false` (no VCS info; every file returns `null` — useful for builds without git history), a preset name (`git-ad-hoc`, `git-eager`, `hardcoded`, `disabled`, `default-v1`, `default-v2`), or a custom object with `initialize`, `getFileCreationInfo` and `getFileLastUpdateInfo` for SVN, Mercurial or other systems. Keep the default presets unless there's a reason not to.

`v4: true` can change site behavior: it namespaces localStorage keys (values visitors already stored may reset once), turns on CSS cascade layers, and switches the `markdown.mdx1Compat` options (`comments`, `admonitions`, `headingIds`) off, so `{#id}` heading IDs and HTML comments in MDX stop working. Run a full build and check the site after enabling it.

Flags can also be set granularly (`future: {v4: {useCssCascadeLayers: false}}`) if one causes trouble (CSS cascade layers occasionally interact with aggressive custom CSS). Strict-MDX direction to adopt now: prefer `.mdx` extension for files using JSX, `:::note[Title]` bracket syntax for admonition titles, `{/* comments */}` not `<!-- comments -->` (blog truncation: `{/* truncate */}`), and `{/* #id */}` heading IDs in MDX.

## CLI commands

```bash
npm start                     # dev server (fast, but skips build-only checks)
npm run build                 # production build → build/  (THE real test)
npm run serve                 # serve the production build locally
npm run clear                 # clear caches (.docusaurus, node_modules/.cache) — fixes weird states
npm run swizzle               # theme component customization (see theming.md)
npm run write-translations    # extract i18n strings
npm run write-heading-ids     # add explicit heading IDs; --syntax mdx-comment writes {/* #id */},
                              # --migrate converts existing IDs, --overwrite regenerates, --maintain-case
npx docusaurus docs:version 1.0.0   # snapshot a docs version
npm run deploy                # GitHub Pages deploy shortcut
```

`start` does not verify broken links, SSR safety, or anchors — always `build` before merging.

## Common build errors

| Symptom | Cause / fix |
|---|---|
| "Could not parse expression with acorn" / MDX compile error | Unescaped `{` or `<` in markdown (e.g. `<10ms`, generic types). Escape (`\<`, `&lt;`), wrap in backticks, or use `{'{'}`. |
| Broken link/anchor errors on build only | Expected — build is the link checker. Fix links; don't downgrade `onBrokenLinks`. |
| "window is not defined" / "document is not defined" | SSR: browser API at module/render scope. Wrap in `<BrowserOnly>`, `useIsBrowser()`, or dynamic-import inside `useEffect`. |
| Stale/odd behavior after config or dep changes | `npm run clear` then rebuild. |
| Images 404 in production but fine in dev | Wrong `baseUrl` or absolute `/img/...` path used where `useBaseUrl`/relative path needed. |
| GitHub Pages assets 404 | `baseUrl` must be `'/<projectName>/'` for project pages. |
