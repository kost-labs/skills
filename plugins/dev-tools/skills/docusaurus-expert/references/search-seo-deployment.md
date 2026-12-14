# Search, SEO & Deployment

## Contents
- [Search options](#search-options)
- [Algolia DocSearch](#algolia-docsearch)
- [Local search](#local-search)
- [SEO](#seo)
- [Analytics](#analytics)
- [Building & testing](#building--testing)
- [Deployment targets](#deployment-targets)
- [GitHub Actions CI/CD](#github-actions-cicd)

## Search options

| Option | When |
|---|---|
| **Algolia DocSearch** | Public docs sites — free for OSS/technical docs, best UX, contextual (version/locale-aware) |
| **Local search plugin** | Private/internal sites, air-gapped deploys, no third-party dependency wanted |
| **Typesense DocSearch** | Self-hosted open-source alternative with a crawler |
| **Custom (swizzle SearchBar)** | Existing search infra (Elastic, etc.) |

## Algolia DocSearch

Apply at docsearch.algolia.com (free for developer docs/technical blogs). Algolia crawls weekly.

```ts
themeConfig: {
  algolia: {
    appId: 'YOUR_APP_ID',
    apiKey: 'YOUR_SEARCH_API_KEY',   // public search-only key — safe to commit
    indexName: 'YOUR_INDEX',
    contextualSearch: true,          // keep true: filters by version + language facets
    searchPagePath: 'search',
    // askAi: 'YOUR_ASK_AI_ASSISTANT_ID',   // optional, DocSearch v4 only (see below)
  },
},
```

**DocSearch v4 and Ask AI (Docusaurus 3.9+)**: `@docusaurus/theme-search-algolia` 3.10.2 accepts `@docsearch/react` `^3.9.0 || ^4.3.2`. DocSearch v4 is opt-in — existing v3 sites upgrade the package (`npm update @docsearch/react`) and can also stay on v3. DocSearch 5.x is published on npm but is outside that range, so don't install it on a 3.x site. Ask AI is off by default even on v4: create an Ask AI assistant on an Algolia index that has it enabled, then set `themeConfig.algolia.askAi` either to the assistant ID string or to an object `{assistantId, indexName, apiKey, appId, suggestedQuestions}` (`suggestedQuestions` defaults to `false`; suggested questions need 3.10's DocSearch 4.x support). Other options worth knowing: `externalUrlRegex`, `replaceSearchResultPathname`, `searchParameters`, `insights` (default `false`).

If results go missing, check the index has the facets `docusaurus_tag`, `language`, `version`, `type` — misconfigured crawlers are the #1 support issue. If not using the classic preset, install `@docusaurus/theme-search-algolia`.

## Local search

Most-used community plugin: `@easyops-cn/docusaurus-search-local` — builds a client-side index at build time, works offline, supports contextual search and highlighting:

```ts
themes: [
  ['@easyops-cn/docusaurus-search-local', {hashed: true, indexBlog: false, docsRouteBasePath: '/'}],
],
```

Fine for small–medium sites; index download size grows with content, so very large sites should prefer Algolia/Typesense.

## SEO

- **Per-page**: front matter `title`, `description`, `keywords`, `image` — write real descriptions everywhere; they become `<meta>`, og:, and twitter: tags.
- **Global**: `themeConfig.image` (default social card), `themeConfig.metadata`, `headTags` for JSON-LD structured data or preconnects.
- **In React pages**: `import Head from '@docusaurus/Head'` for arbitrary head tags.
- **Sitemap**: `@docusaurus/plugin-sitemap` is in the classic preset — automatic, respects `noindex` pages.
- **robots.txt**: put in `static/`. Staging sites: set `noIndex: true` in config instead of relying on robots.
- **Canonical URLs** are emitted from `url` + `baseUrl` — make them correct and pick `trailingSlash` once, forever.
- i18n sites get automatic hreflang alternates.
- Because every route pre-renders to static HTML, there is no SPA-SEO penalty — but broken links do hurt, hence `onBrokenLinks: 'throw'`.
- URL changes require `@docusaurus/plugin-client-redirects` (creates client-side redirect stub pages) or host-level redirects (better; e.g. `_redirects` on Netlify).

## Analytics

`@docusaurus/plugin-google-gtag` (in preset options: `gtag: {trackingID: 'G-XXX', anonymizeIP: true}`). Privacy-friendlier alternatives (Plausible, Umami) integrate via `scripts`/`headTags`.

## Building & testing

```bash
npm run build     # static site → build/ ; runs all link/anchor validation + SSR
npm run serve     # test the real build locally
```

Treat `build` as CI's test suite for docs: it fails on broken links, bad anchors, duplicate routes, MDX errors, and SSR crashes. Never ship from `start` impressions alone.

## Deployment targets

Any static host works — the output is plain files.

| Host | Notes |
|---|---|
| **GitHub Pages** | Free; set `url: 'https://<user>.github.io'`, `baseUrl: '/<repo>/'` (project pages), `organizationName`, `projectName`, `deploymentBranch: 'gh-pages'`. Deploy via Actions (preferred) or `GIT_USER=<user> npm run deploy`. |
| **Netlify** | Build cmd `npm run build`, dir `build`. Ensure trailingSlash consistency with Netlify's "Pretty URLs". Deploy previews on PRs are excellent for docs review. |
| **Vercel** | Auto-detects Docusaurus; preview deployments per PR. |
| **Cloudflare Pages/Workers** | Fast global CDN; build output `build`. |
| **S3/CloudFront, Azure Static Web Apps, internal nginx** | Just upload `build/`. |

For internal/regulated hosting, the static output can be served from any controlled environment (nginx container, S3 behind SSO proxy) — no server runtime to validate.

## GitHub Actions CI/CD

Two-workflow pattern — test PRs, deploy on main:

```yaml
# .github/workflows/deploy.yml
name: Deploy Docusaurus
on:
  push: {branches: [main]}
permissions: {contents: read, pages: write, id-token: write}
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: {fetch-depth: 0}          # full history for showLastUpdateTime/Author
      - uses: actions/setup-node@v4
        with: {node-version: 22, cache: npm}
      - run: npm ci
      - run: npm run build
      - uses: actions/upload-pages-artifact@v3
        with: {path: build}
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment: {name: github-pages, url: ${{ steps.deployment.outputs.page_url }}}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

```yaml
# .github/workflows/test.yml — on: pull_request; same build steps, no deploy
```

The PR workflow makes `npm run build` a required check — this is what keeps links unbroken. Enable `future: {faster: true}` and CI caching to keep large-site builds quick.
