---
name: skills-marketplace-manager
description: >-
  Package agent skills as plugins and publish them from one git repo so they
  install on every major agent host: Claude Code, OpenAI Codex, GitHub Copilot
  CLI, Grok Build (formerly Cursor), Gemini CLI, and any agent through
  npx skills. Scaffold plugins, write and validate plugin.json and
  marketplace.json files for each host, version and release, rename or
  consolidate plugins without stranding installs, and debug why a plugin
  installs the wrong skills or won't update. Use whenever the user works on a
  plugin.json or marketplace.json, packages skills into a plugin, builds or
  restructures a skills marketplace or library repo, wants one repo to work
  across several AI tools, or asks why a plugin won't install or update.
compatibility: >-
  Any agent that can read and write files. Running the validators and test
  installs needs a shell plus the host CLIs being tested (claude, codex,
  copilot, gemini, npx).
---

# Skills Marketplace Manager

A **skill** is a folder with a `SKILL.md` (the open Agent Skills format). A **plugin** bundles skills, and on
some hosts agents, hooks and MCP servers. A **marketplace** is a git repo with a catalog file listing plugins.
Each host reads its own catalog file, but they overlap, so one repo can serve all of them. Per-host formats and
commands are in `references/hosts.md`; Claude Code's full schema in `references/schemas.md`; step-by-step
procedures in `references/workflows.md`.

## The rules that prevent most problems

1. **One folder per plugin.** Put each plugin in `plugins/<plugin>/` with its skills in `skills/<skill>/`, and point
   every catalog entry at that folder. Codex and Copilot CLI ignore Claude's per-entry `skills` list, so a plugin
   whose source is the repo root installs every skill in the repo on those hosts.
2. **Names are permanent API.** Skill, plugin and marketplace names are what users install and invoke. A skill's
   `name` must equal its folder name. Rename only with a major version and a migration note; Claude Code also
   honours a `renames` map in its marketplace file.
3. **Plugins are cached copies.** Hosts copy the plugin folder; nothing may reference files outside it (`../shared`
   breaks). Skills inside one plugin can refer to each other by name; don't rely on paths into another plugin.
4. **Versions decide updates.** Where a manifest sets `version`, users only get changes when it changes. Either bump
   it on every release or leave it out everywhere so installs track commits. Never set it in one file and not
   another.
5. **One source of truth, generated copies.** Keep `.claude-plugin/marketplace.json` as the source and generate the
   other hosts' catalogs from it, with a check that fails when they drift.
6. **Claim only what you tested.** List a host in the README only after a real install on that host gave the right
   skills. Hosts change fast; date the results.

## Standard repo shape

```
my-skills/
├── .claude-plugin/marketplace.json   # Claude Code, Copilot CLI; Codex reads it as legacy
├── .agents/plugins/marketplace.json  # Codex native catalog (generated)
├── .cursor-plugin/marketplace.json   # Grok Build catalog (generated)
├── plugins/
│   └── toolkit-a/
│       ├── plugin.json               # Agent Plugins manifest: Codex, Copilot, Grok Build
│       └── skills/<skill>/SKILL.md   # also found by npx skills and gemini skills install
├── scripts/                          # catalog builder, skill lint, smoke test
└── README.md                         # tested-host table and install lines per host
```

A Claude Code manifest at `plugins/<plugin>/.claude-plugin/plugin.json` is optional: with `"strict": false` or no
manifest, Claude Code uses the catalog entry and finds `skills/` by convention.

## Core workflows (details in references/workflows.md)

- **Scaffold a plugin:** folder, `plugin.json`, skills, catalog entry, regenerate the other catalogs, validate,
  test-install on each host you claim.
- **Release:** validate, run the smoke test, merge to the release branch, tag `vX.Y.Z` (major for renames or
  removals, minor for new skills, patch for fixes).
- **Rename or remove:** major version, `renames` entry for Claude Code, a README migration note for other hosts.
- **Consolidate marketplaces:** move plugin folders into one repo; old repos keep a README pointing at the new one.
- **Debug:** wrong skills installed, nothing installed, stale copy: see the table in workflows.md.

## Skill portability checks

Before publishing, each `SKILL.md` should:
- use only the spec frontmatter keys (`name`, `description`, `license`, `compatibility`, `metadata`,
  `allowed-tools`), with string values under `metadata`;
- keep `description` at or under 1024 characters and say what the skill does and when to use it;
- stay under 500 lines, with long material in `references/`;
- avoid host-only syntax (such as `$ARGUMENTS` or a host's tool names) unless `compatibility` names that host;
- say "the agent" rather than one product's name, and give a fallback where it relies on sub-agents or browsers;
- name anything it needs (a CLI, Python, an account) in `compatibility`.
