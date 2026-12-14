# Workflows

## Contents
- [Scaffold a new plugin](#scaffold-a-new-plugin)
- [Release discipline](#release-discipline)
- [Rename a plugin (or fix a typo'd name)](#rename-a-plugin-or-fix-a-typod-name)
- [Consolidate several marketplaces into one](#consolidate-several-marketplaces-into-one)
- [CI for a marketplace repo](#ci-for-a-marketplace-repo)
- [Debugging install/update failures](#debugging-installupdate-failures)

## Scaffold a new plugin

1. Create the folder: `mkdir -p plugins/<name>/skills`.
2. Write `plugins/<name>/plugin.json` (Agent Plugins format, see hosts.md): name (kebab-case, final), description,
   author, license, repository.
3. Add skills as `skills/<skill-name>/SKILL.md` folders (use a skill-authoring skill for the skills themselves).
4. Add the entry to `.claude-plugin/marketplace.json`: `name`, `source: "./plugins/<name>"`, `description`. Leave
   out `skills` lists and `strict` so every host discovers the same skills.
5. Regenerate the Codex and Grok Build catalogs from it (a small script; fail CI if they drift).
6. Validate: `claude plugin validate . --strict`, plus a lint for the skill rules in SKILL.md.
7. Test the user path on each host you claim, from a local path first and then from the pushed branch, and check
   the count of installed skills: Claude Code (`claude plugin marketplace add ./`), Codex
   (`codex plugin marketplace add ./`), Copilot CLI, `gemini skills install <dir>`, `npx skills add ./ --list`.
8. Commit, push, and update the README's install lines.

## Release discipline

Every content change that should reach users = a release:

1. Edit skill/plugin content.
2. If manifests carry `version`, bump it everywhere (semver: patch = fixes/wording, minor = new skills, major = renames/removals/breaking layout). If they don't, installs track commits and the release tag records the version.
3. `claude plugin validate . --strict` and the cross-host smoke test.
4. Commit, then tag the release (`vX.Y.Z` for the whole repo, or `<plugin>-v<version>` per plugin).
5. Push. Users receive it on their next marketplace refresh — no announcement mechanism exists, so changelogs live in the README or GitHub releases.

Anti-pattern: editing shipped content without a bump. The docs' version-management fallback chain makes behavior version-dependent — an explicit, always-bumped `version` is the only predictable path.

## Rename a plugin (or fix a typo'd name)

Applies to fixing misspelled plugin names (e.g. a `501k`→`510k` correction):

1. In `plugins[]`, change the entry's `name` to the new name (and the folder + `plugin.json` name to match).
2. Add to the marketplace `renames` map: `"old-name": "new-name"`.
3. Bump the plugin version (major — it's a breaking identity change).
4. `claude plugin validate .` — verifies the rename chain terminates correctly.
5. Keep the rename entry forever (append-only). Later renames chain: add `"new-name": "newer-name"` as a second entry, don't edit the first.

Users on Claude Code versions that support `renames` migrate automatically (minimum version: check docs); older clients may see plugin-not-found for the old name — note the rename in the README for them. **Marketplace names can't be renamed this way**: registering a marketplace under a corrected name is a new marketplace; users of the old one must run `/plugin marketplace add` for the new name (and optionally remove the old). Ship the old repo a final README pointing at the new name.

## Consolidate several marketplaces into one

Goal: N single-plugin repos → one aggregate marketplace.

1. Create (or choose) the aggregate repo with `.claude-plugin/marketplace.json` and `metadata.pluginRoot: "./plugins"`.
2. For each source repo, either **move** the plugin folder into `plugins/` (simplest; history via `git subtree`/`git filter-repo` if you care) or **reference in place** with a `github`/`git-subdir` source (keeps the old repo authoritative — right if it has independent contributors or releases).
3. Preserve every plugin's existing `name` and continue its version sequence — installs key on name, and a version reset to 0.x would look like a downgrade to humans (Claude Code compares strings, but don't confuse people).
4. Validate; test-install each plugin from the aggregate locally.
5. In each old marketplace repo: replace README install instructions with the aggregate's (`/plugin marketplace add you/aggregate` + `/plugin install name@aggregate`), and either archive the repo or leave a tombstone marketplace.json. There is no automatic migration across marketplace names — the README pointer is the migration path, so make it loud.
6. Going forward, new plugins get folders + entries in the aggregate only.

Decision rule for move-vs-reference: solo-maintained, same release rhythm → move into the monorepo; external contributors, separate issue trackers, or big binaries → reference via `git-subdir`.

## CI for a marketplace repo

Minimal GitHub Actions check on every PR:

```yaml
name: validate
on: [pull_request, push]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm install -g @anthropic-ai/claude-code
      - run: claude plugin validate . --strict
```

Add a job that installs one plugin on Codex and Copilot CLI and checks that only that plugin's skills arrive, and
a job that rebuilds the generated catalogs and fails on any difference.

Worth adding as the repo grows: a script asserting every `plugins/*/` folder has a marketplace entry and vice versa; a check that any diff under `plugins/<x>/` includes a `version` bump in that plugin's manifest; markdown lint over SKILL.md files.

## Debugging install/update failures

| Symptom | Likely cause → fix |
|---|---|
| Install: plugin not found | Name mismatch entry vs `plugin.json`, or marketplace not refreshed → `/plugin marketplace update` |
| Update never arrives | `version` not bumped, or pinned in the *marketplace entry* overriding plugin.json — keep version in one place |
| Old name broken after rename | Older client without `renames` support (check docs for the minimum) or rename chain doesn't terminate — `claude plugin validate .` |
| Relative-source plugin fails | Marketplace was added via direct URL to marketplace.json → host as git repo, or switch sources to `github` |
| Works locally, fails from GitHub | Files referenced outside the plugin dir (cache copy severs `../`), or case-sensitive path mismatch |
| Codex or Copilot installs every skill in the repo | Plugin `source` is the repo root with a `skills` list; those hosts ignore the list → one folder per plugin |
| Gemini CLI extension install finds nothing | `gemini extensions install` takes a repo root only → use `gemini skills install <url> --path <folder>` |
| Skill in plugin never triggers | Packaging is fine — description problem; hand to skill-creator's description optimizer |
| Validation rejects a field | Field newer than installed Claude Code (see version gates in schemas.md) — remove or require newer version |
