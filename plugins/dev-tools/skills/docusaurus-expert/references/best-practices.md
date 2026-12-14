# Best Practices, Standards & Quality Checklist

## Contents
- [Repository & authoring standards](#repository--authoring-standards)
- [Writing standards](#writing-standards)
- [Docs-as-code workflow](#docs-as-code-workflow)
- [Performance](#performance)
- [Accessibility](#accessibility)
- [Controlled / formal documentation patterns](#controlled--formal-documentation-patterns)
- [PDF export](#pdf-export)
- [Pre-launch checklist](#pre-launch-checklist)

## Repository & authoring standards

Establish these conventions in the repo (and a CONTRIBUTING.md) before content grows:

- **File names**: lowercase-kebab-case; `.mdx` iff the file uses JSX/imports.
- **One ordering convention**: number-prefixed folders/files (`01-intro.md`) *or* `sidebar_position` — not both.
- **Front matter minimum** per doc: `title`, `description`. Add `sidebar_label` when titles are long.
- **Headings**: single H1 (or none, using `title`), start at `##`, never skip levels, use explicit heading IDs on headings that are externally linked (`{/* #anchor */}` in MDX; `{#anchor}` only in CommonMark-parsed `.md`).
- **Links**: relative file paths with extensions (`./sibling.md`, `../other/page.md`).
- **Imports**: `@site/src/...` always.
- **Shared snippets**: `_partials/` folders with `_`-prefixed MDX files, imported where needed — never copy-paste content that must stay in sync.
- **Images**: co-located `img/` per section; alt text mandatory; prefer SVG/Mermaid for diagrams.
- Keep `onBrokenLinks`, `onBrokenAnchors`, `onDuplicateRoutes`, and markdown broken-link hooks at `'throw'`. Loosening these to make a build pass is technical debt with interest.

## Writing standards

- Follow Diátaxis intent separation: don't let tutorials drift into reference dumps, or how-tos into concept essays.
- Page titles: task-oriented verbs for guides ("Configure SSO"), nouns for reference ("Configuration schema").
- First paragraph answers "what is this page and when do I need it" — it doubles as the `description`.
- Use admonitions purposefully: `note` (context), `tip` (better way), `info` (neutral fact), `warning` (can go wrong), `danger` (data loss/security). Overuse deadens them.
- Code samples must be copy-pasteable and complete; use `title=` on code blocks to show file paths; tabs+`groupId` for OS/language variants.
- Prefer tables for option/parameter reference; prose for reasoning.
- Date-stamp or auto-stamp anything that goes stale (`showLastUpdateTime`).

## Docs-as-code workflow

- Docs live in git, change via PR, and the production build is a required CI check.
- Review docs PRs with the same rigor as code: correctness, structure, link hygiene.
- Optional but high-value CI additions: markdown linting (markdownlint), prose linting (Vale with a style guide), spell-check (cspell), and link-checking external URLs on a schedule (build only validates internal links).
- Preview deployments (Netlify/Vercel/Cloudflare) per PR let reviewers read rendered output instead of diffs.
- Keep the Docusaurus version current: minor upgrades in 3.x are low-risk (`npm outdated`, changelog at docusaurus.io/changelog); 3.10 is the last 3.x line, so enable `future: {v4: true}` early (and test the build) so the eventual v4 jump is a non-event.

## Performance

- `future: {faster: true}` (Rspack/SWC/Lightning CSS, plus `gitEagerVcs` for fast last-update metadata) — the single biggest build-speed lever; measure before/after on your own site.
- Optimize images: `@docusaurus/plugin-ideal-image` for photos; SVG for diagrams; compress before commit.
- Don't import heavy libraries at page top-level in MDX — lazy-load inside components.
- Audit with Lighthouse against the production build; docs sites should score ~100 on performance/SEO given static rendering.
- Large sites: limit built versions (`onlyIncludeVersions`) in dev/preview builds.

## Accessibility

- Maintain WCAG AA contrast in both light and dark mode (validate the Infima primary ramp).
- Meaningful alt text; empty `alt=""` only for decorative images.
- Don't convey meaning by color alone in diagrams; Mermaid themes need contrast checks too.
- Preserve heading hierarchy (screen-reader navigation depends on it).
- Test keyboard navigation after any navbar/sidebar swizzle; the stock theme is accessible — customizations are where regressions enter.

## Controlled / formal documentation patterns

For documentation that must satisfy formal review or regulatory processes (design history files, SOPs, compliance docs) — while keeping the site itself generic:

- **Traceability**: git history is the audit trail. Enforce PR review + protected branches; use `showLastUpdateTime`/`showLastUpdateAuthor`; tag releases and cut `docs:version` snapshots in the same release PR so each doc set is traceable to a software version.
- **Document metadata**: front matter is structured data — add custom fields (`document_id`, `revision`, `approved_by`, `effective_date`) and render them with a small swizzled `DocItem/Content` wrapper or an imported `<DocMeta/>` partial component. `customProps` on sidebar items can carry status badges.
- **Multi-instance separation**: separate plugin instances for product docs vs. process/SOP docs vs. records, each with its own versioning cadence and sidebar (see sidebars-and-structure.md).
- **Access control**: Docusaurus output is static — auth happens at the host (SSO proxy, Cloudflare Access, Netlify password/JWT). Don't put confidential content in a public repo's history.
- **Immutable releases**: archive released doc versions as standalone static builds on immutable URLs if your process requires frozen records rather than editable versioned docs.
- **Draft control**: `draft: true` (excluded from build) and `unlisted: true` (built but hidden) map well to document lifecycle states.

## PDF export

Docusaurus has no built-in PDF export. Options, in order of typical fit:
- `docusaurus-prince-pdf` (uses Prince, commercial) or `docs-to-pdf` (Puppeteer-based, free) to crawl a built site into a single PDF.
- Browser print stylesheets: Docusaurus pages print reasonably; add `@media print` CSS for polish.
- For per-document controlled PDFs, generate from source markdown with Pandoc in CI instead of scraping the site.

## Pre-launch checklist

- [ ] `npm run build` passes with all `on*` checks at `'throw'`
- [ ] `title`, `url`, `baseUrl`, `favicon`, social card image set; `trailingSlash` chosen explicitly
- [ ] Every page has a `description`; landing page has real content, not template boilerplate
- [ ] Light and dark mode both look right (logo `srcDark`, diagram variants, contrast)
- [ ] Navbar ≤ ~5 items; footer links valid; `editUrl` points to the right branch
- [ ] Search works (Algolia facets or local index) and is scoped per version/locale
- [ ] 404 page reachable and helpful; redirects in place for any changed URLs
- [ ] CI: PR build check + deploy workflow with `fetch-depth: 0`
- [ ] Lighthouse pass on production build (perf/SEO/accessibility)
- [ ] Template leftovers deleted: tutorial docs, sample blog, dinosaur images
