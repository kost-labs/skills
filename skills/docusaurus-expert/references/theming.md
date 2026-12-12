# Theming & Customization

## Contents
- [The customization ladder](#the-customization-ladder)
- [Infima CSS variables](#infima-css-variables)
- [Dark mode](#dark-mode)
- [Stable theme class names](#stable-theme-class-names)
- [Fonts](#fonts)
- [themeConfig reference](#themeconfig-reference)
- [Code highlighting themes](#code-highlighting-themes)
- [Custom pages & components](#custom-pages--components)
- [Swizzling](#swizzling)
- [CSS tooling options](#css-tooling-options)

## The customization ladder

Climb only as high as needed — each rung costs more maintenance:

1. **Infima CSS variables** in `src/css/custom.css` — colors, spacing, fonts, radii. Covers most branding.
2. **Custom CSS** targeting stable `theme-*`/page class names or `className`s you attach.
3. **themeConfig** — navbar, footer, announcement bar, color mode behavior.
4. **Swizzle --wrap** a component — add around, keep original.
5. **Swizzle --eject** a *safe* component — own a copy.
6. **Eject unsafe components / custom theme** — last resort; you now maintain theme internals across upgrades.

## Infima CSS variables

The classic theme is built on Infima. Override in `src/css/custom.css`:

```css
:root {
  --ifm-color-primary: #2e8555;           /* generate the 6 shades below with the
                                             docusaurus.io/docs/styling-layout color picker */
  --ifm-color-primary-dark: #29784c;
  --ifm-color-primary-darker: #277148;
  --ifm-color-primary-darkest: #205d3b;
  --ifm-color-primary-light: #33925d;
  --ifm-color-primary-lighter: #359962;
  --ifm-color-primary-lightest: #3cad6e;

  --ifm-font-family-base: 'Inter', system-ui, sans-serif;
  --ifm-font-family-monospace: 'JetBrains Mono', monospace;
  --ifm-code-font-size: 95%;
  --ifm-heading-font-weight: 700;
  --ifm-spacing-horizontal: 1.5rem;
  --ifm-navbar-height: 3.75rem;
  --ifm-global-radius: 0.4rem;
  --docusaurus-highlighted-code-line-bg: rgba(0, 0, 0, 0.1);
}
```

Always define the full 7-shade primary ramp — hover states, links, and dark-mode contrast depend on it. Check contrast (WCAG AA) for both modes; the docs' color-picker tool validates this. Other frequently-tuned groups: `--ifm-background-color`, `--ifm-navbar-*`, `--ifm-footer-*`, `--ifm-menu-*` (sidebar), `--ifm-toc-*`, `--ifm-alert-*` (admonitions), `--ifm-table-*`. When you need to know a variable's name, inspect the element in devtools — everything visual traces to an `--ifm-*` variable.

## Dark mode

Scope overrides with the `data-theme` attribute:

```css
[data-theme='dark'] {
  --ifm-color-primary: #4e89e8;
  --ifm-background-color: #16181d;
  --docusaurus-highlighted-code-line-bg: rgba(255, 255, 255, 0.12);
}
```

Behavior via `themeConfig.colorMode`: `defaultMode`, `disableSwitch`, `respectPrefersColorScheme: true` (recommended — follow the OS). Provide `logo.srcDark` and dark variants of diagrams/images (`ThemedImage`). Test every custom style in both modes.

## Stable theme class names

Docusaurus guarantees stable `theme-*` and page-level class names for CSS targeting — safer than Infima internals:
`navbar`, `theme-doc-sidebar-container`, `theme-doc-markdown`, `theme-code-block`, `theme-admonition theme-admonition-warning`, `theme-doc-breadcrumbs`, `theme-edit-this-page`, `theme-last-updated`, `docs-doc-page`, `blog-list-page`, plus per-doc classes like `docs-doc-id-<id>`. Combine with `className`/`customProps` on sidebar items and navbar items for targeted styling without swizzling.

## Fonts

Self-host via `@font-face` in custom.css with files in `static/fonts/` (better performance + no third-party requests), or add Google Fonts through the `stylesheets` config array with preconnect `headTags`. Then set `--ifm-font-family-base`/`--ifm-font-family-monospace`.

## themeConfig reference

```ts
themeConfig: {
  image: 'img/social-card.png',            // default og:image
  metadata: [{name: 'twitter:card', content: 'summary_large_image'}],
  colorMode: {respectPrefersColorScheme: true},
  announcementBar: {                        // dismissible top banner
    id: 'v2-release',                       // bump id to re-show after changes
    content: '🎉 v2.0 is out — <a href="/blog/v2">read the announcement</a>',
    isCloseable: true,
  },
  navbar: {/* see sidebars-and-structure.md */},
  footer: {
    style: 'dark',
    links: [
      {title: 'Docs', items: [{label: 'Getting Started', to: '/docs/intro'}]},
      {title: 'Community', items: [{label: 'GitHub', href: 'https://github.com/...'}]},
    ],
    logo: {src: 'img/logo.svg', href: '/'},
    copyright: `Copyright © ${new Date().getFullYear()} MyCo`,
  },
  tableOfContents: {minHeadingLevel: 2, maxHeadingLevel: 4},
  docs: {sidebar: {hideable: true, autoCollapseCategories: true}},
  prism: {/* below */},
}
```

## Code highlighting themes

```ts
import {themes as prismThemes} from 'prism-react-renderer';

prism: {
  theme: prismThemes.github,
  darkTheme: prismThemes.dracula,
  additionalLanguages: ['bash', 'diff', 'json'],
  magicComments: [
    {className: 'theme-code-block-highlighted-line', line: 'highlight-next-line',
     block: {start: 'highlight-start', end: 'highlight-end'}},
    {className: 'code-block-error-line', line: 'error-next-line'},  // custom
  ],
},
```

Available themes include github, dracula, vsDark, vsLight, nightOwl, oceanicNext, palenight, okaidia, and more from `prism-react-renderer`.

## Custom pages & components

- `src/pages/foo.tsx` → `/foo`; `src/pages/index.tsx` is the landing page. Use `@theme/Layout` as the wrapper so navbar/footer/theming apply.
- Landing pages: build with Infima utility classes (`container`, `row`, `col col--4`, `hero hero--primary`, `button button--secondary button--lg`) before reaching for a CSS framework.
- Custom components for docs live in `src/components/` and are imported into MDX via `@site/src/components/...`.
- `<BrowserOnly>` / `useIsBrowser()` for anything touching `window` — every page is server-side rendered at build time.
- `useDocusaurusContext()` for siteConfig access; `useBaseUrl()` for asset URLs; `<Link>` from `@docusaurus/Link` for internal navigation.

## Swizzling

Swizzling replaces or wraps theme components by shadowing them in `src/theme/`.

```bash
npm run swizzle -- --list                                  # see components + safety levels
npm run swizzle @docusaurus/theme-classic Footer -- --wrap  # safer: decorate original
npm run swizzle @docusaurus/theme-classic Footer -- --eject # riskier: own a full copy
```

Wrap pattern:

```tsx
// src/theme/Footer/index.tsx
import Footer from '@theme-original/Footer';
import type FooterType from '@theme/Footer';
import type {WrapperProps} from '@docusaurus/types';

export default function FooterWrapper(props: WrapperProps<typeof FooterType>) {
  return (
    <>
      <Footer {...props} />
      {/* extra content below original footer */}
    </>
  );
}
```

Rules of engagement:
- Prefer **wrap** over eject; prefer CSS over either.
- Respect safety levels (`--list` shows safe / unsafe / forbidden). Ejecting *unsafe* components means manual merges on upgrades — budget for it or don't do it.
- Restart the dev server after swizzling.
- After each Docusaurus upgrade, re-check ejected components against the new originals (`git diff` against a fresh eject).
- **`Root`** is special: create `src/theme/Root.tsx` directly (no CLI needed) to wrap the whole app in context providers (auth, analytics, feature flags). It never unmounts.
- Common legitimate swizzles: `Footer` (custom layout), `DocItem/Footer` (per-page metadata like doc IDs/approval status), `NavbarItem` types, `SearchBar` (custom search), `CodeBlock` (extra buttons), `Admonition` (custom types), `BlogPostItem` (custom blog cards).

## CSS tooling options

- **CSS Modules**: `*.module.css` imported into components — scoped, zero config. Default choice for component styles.
- **Sass**: `docusaurus-plugin-sass` + `.scss` / `.module.scss`.
- **Tailwind**: possible via PostCSS config but fights Infima's design tokens; only adopt for heavily custom landing pages, and scope it.
- CSS-in-JS works but must be SSR-safe.
