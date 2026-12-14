---
name: marketplace-manager
description: >-
  Manage Claude Code plugins and plugin marketplaces — scaffold new plugins,
  validate manifests, bump versions, publish releases, rename or consolidate
  plugins across marketplaces, and maintain a multi-plugin marketplace repo.
  Use this skill whenever the user works on a plugin.json or marketplace.json,
  wants to package skills into a plugin, create or restructure a plugin
  marketplace, fix plugin naming, release a new plugin version, migrate
  plugins between repos/marketplaces, or debug why a plugin won't install or
  update. Trigger it for phrases like "add this skill to my toolkit",
  "publish my plugin", "bump the version", "consolidate my marketplaces",
  or "why isn't my plugin updating".
---

# Marketplace Manager

Claude Code plugins bundle skills, agents, hooks, MCP servers, and LSP servers; marketplaces are git-hosted catalogs (`.claude-plugin/marketplace.json`) that distribute them. This skill keeps a plugin portfolio healthy: correct manifests, disciplined versioning, and migrations that never strand installed users. Exact schemas live in `references/schemas.md`; step-by-step procedures in `references/workflows.md`.

## The rules that prevent 90% of problems

1. **Versions drive updates.** If `version` is set in `plugin.json` (or the marketplace entry), users only receive updates when that string changes. Bump it on *every* release — an unbumped version with changed content is the #1 "my plugin won't update" cause. Keep one authoritative version (prefer `plugin.json`) and don't contradict it in the marketplace entry.
2. **Names are permanent API.** Plugin and marketplace names are public (`/plugin install name@marketplace`), kebab-case, and referenced by every installed user. Never rename by editing in place — use the `renames` map (see below) so existing installs migrate automatically.
3. **Plugins are cached copies.** Installation copies the plugin directory to `~/.claude/plugins/cache`; a plugin cannot reference files outside its own directory (`../shared` breaks). Shared content must be duplicated, symlinked, or restructured.
4. **Validate before pushing.** `claude plugin validate .` from the marketplace root (or `/plugin validate .` inside a session) catches schema errors, bad rename chains, and unrecognized fields. Make it a pre-push habit or CI check.
5. **Marketplace names are one-per-user.** Adding a second marketplace with the same `name` replaces the first — a reason to consolidate into one marketplace rather than one-per-repo. Avoid the reserved Anthropic names (listed in schemas.md).

## Standard repo shape (single marketplace, many plugins)

```
my-marketplace/
├── .claude-plugin/marketplace.json     # the catalog
├── plugins/
│   ├── toolkit-a/
│   │   ├── .claude-plugin/plugin.json  # name, description, version, author
│   │   └── skills/<skill-name>/SKILL.md
│   └── toolkit-b/…
└── README.md                           # install instructions per plugin
```

With `"metadata": {"pluginRoot": "./plugins"}` in marketplace.json, entries can use bare `"source": "toolkit-a"`. Plugins can also live in *other* repos (source type `github`/`git-subdir`) — right when a plugin has its own release cadence or contributors; relative-path plugins in one repo are simpler for a solo maintainer.

## Core workflows (details in references/workflows.md)

- **Scaffold a plugin**: create `.claude-plugin/plugin.json` + `skills/` layout, validate, add a marketplace entry, test locally with `/plugin marketplace add ./path` + `/plugin install`.
- **Release**: content change → bump `version` (semver) → validate → commit/tag → push. Users get it on next marketplace refresh.
- **Rename or remove**: add to `renames` (append-only history; chains must terminate at a current name or `null`), keep the old entry mapped forever.
- **Consolidate marketplaces**: move plugin folders into the aggregate repo, add entries, then in the *old* marketplace repo leave a tombstone marketplace.json whose entries point at the new repo via `github` sources — or document the one-time `/plugin marketplace add` switch in its README. Users of the old marketplace name need the manual switch (marketplace names can't redirect); plugin `renames` only work within a marketplace.
- **Debug install/update failures**: check `claude plugin validate`, version pinning, source reachability, cache staleness (`/plugin marketplace update <name>`), and Claude Code version gates on newer fields (noted per-field in schemas.md).

## Judgment notes

- Marketplace entries can carry `category`, `tags`, `keywords`, `displayName` — cheap discoverability; fill them once per plugin.
- Write each plugin's skill descriptions as if competing for triggering (they are) — that's skill-creator territory; this skill owns the packaging around it.
- License field is SPDX (`MIT`); include it, plus `repository`, so provenance survives the cache copy.
- Treat marketplace.json like a public API surface in reviews: a typo in a name ships to every user who adds the marketplace.
