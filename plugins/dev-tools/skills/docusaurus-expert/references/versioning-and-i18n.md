# Versioning & Internationalization

## Contents
- [Versioning model](#versioning-model)
- [Creating and managing versions](#creating-and-managing-versions)
- [Version configuration](#version-configuration)
- [Versioning best practices](#versioning-best-practices)
- [i18n model](#i18n-model)
- [Translation workflow](#translation-workflow)
- [i18n best practices](#i18n-best-practices)

## Versioning model

- `docs/` is always the **current** version (work-in-progress, labeled "Next", served at `/docs/next` once versions exist).
- `npx docusaurus docs:version 1.0` snapshots `docs/` → `versioned_docs/version-1.0/` + `versioned_sidebars/version-1.0-sidebars.json` + appends to `versions.json`.
- The **latest** version (default `/docs` URL) is the most recent snapshot by default; override with `lastVersion`.

```
website/
├── docs/                              # current ("Next")
├── versioned_docs/
│   ├── version-2.0/                   # latest by default
│   └── version-1.0/
├── versioned_sidebars/
└── versions.json                      # ["2.0", "1.0"] newest→oldest
```

## Creating and managing versions

```bash
npx docusaurus docs:version 2.0        # cut version 2.0 from current docs/
# multi-instance: docusaurus docs:version:<pluginId> 2.0
```

Delete a version: remove from `versions.json`, delete its `versioned_docs/` and `versioned_sidebars/` entries.

Add the navbar switcher: `{type: 'docsVersionDropdown', position: 'right'}` (plus `dropdownItemsAfter` for links to archived docs).

## Version configuration

```ts
docs: {
  lastVersion: 'current',              // e.g. when the "current" docs track the live product
  includeCurrentVersion: true,         // false to hide work-in-progress /next docs
  onlyIncludeVersions: ['current', '2.0', '1.0'],   // limit builds (faster CI, previews)
  versions: {
    current: {label: '3.0-dev 🚧', path: 'next', banner: 'unreleased'},
    '2.0':   {label: '2.0', path: ''},               // serve latest at /docs
    '1.0':   {label: '1.0', banner: 'unmaintained', badge: true},
  },
},
```

Banners: `unreleased` (this is unpublished docs) and `unmaintained` (old version) render automatic notices linking to the latest version.

## Versioning best practices

- **Version sparingly.** Snapshot on major/minor releases only — never patches. Every version multiplies build time, search index size, and maintenance surface.
- **Keep ≤ ~10 live versions.** Archive ancient versions as separately-deployed static builds on immutable URLs (like Docusaurus itself archives old sites) and link them from the dropdown.
- **Prepare docs for versioning from day one** even if you never version: absolute `@site/` imports, relative image/link paths within `docs/`, file-path links. These conventions are what make snapshots self-contained.
- **Fix bugs in all affected versions** — versioned docs aren't frozen; edit `versioned_docs/` directly for corrections.
- **Linking across versions** is rare and usually a smell; if needed, use explicit URL paths (`/docs/1.0/...`).
- Consider *not* versioning: if users should always be on the latest release (SaaS), a single continuously-updated version with a changelog beats versioned docs.
- If docs must track formal releases (regulated/QMS contexts), align `docs:version` cuts with release tags in the same commit/PR that finalizes the release, so the doc snapshot is traceable to the software version.

## i18n model

```ts
i18n: {
  defaultLocale: 'en',
  locales: ['en', 'de', 'ja'],
  localeConfigs: {ja: {label: '日本語', direction: 'ltr', htmlLang: 'ja'}},
},
```

Each locale is a separate build/route tree (`/de/docs/...`). Translated content lives in `i18n/<locale>/`:

```
i18n/de/
├── code.json                                   # React/theme label strings
├── docusaurus-theme-classic/{navbar,footer}.json
└── docusaurus-plugin-content-docs/current/     # translated markdown mirrors docs/
```

## Translation workflow

```bash
npm run write-translations -- --locale de   # extract JSON label files
# copy docs/** → i18n/de/docusaurus-plugin-content-docs/current/** and translate
npm run start -- --locale de                # preview one locale (dev runs a single locale)
npm run build                               # builds all locales
```

Add `{type: 'localeDropdown', position: 'right'}` to the navbar. Untranslated pages fall back to the default locale content (with the default-language text — Docusaurus doesn't machine-translate).

## i18n best practices

- Run `write-heading-ids` (with `--syntax mdx-comment` for MDX content) before translating so anchors stay stable across languages.
- Translate the `code.json` + navbar/footer JSON first — a fully-chromed UI with fallback content beats a half-translated mess.
- Git-based translation (checked-in markdown copies) suits small teams; for ongoing translation at scale, use Crowdin or a similar TMS synced to the `i18n/` tree.
- Each locale multiplies build time; use `--locale` in dev and consider per-locale deployments for very large sites.
- hreflang tags are emitted automatically for SEO.
