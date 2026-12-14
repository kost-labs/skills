# KostLabs Skills: rules for agents and contributors

One `SKILL.md` source per skill under `plugins/<plugin>/skills/<skill>/`. Plugins are listed in
`.claude-plugin/marketplace.json` (marketplace name `kostlabs`), the source of truth for every host catalog.
See `README.md` for the host table and install lines.

## Skills

- Frontmatter uses only spec keys: `name` (equal to the folder name), `description` (at most 1024 characters, says
  what and when), and optional `license`, `compatibility`, `metadata` (string values only), `allowed-tools`.
- `SKILL.md` stays under 500 lines; long material goes in `references/`.
- Write for any agent: say "the agent", not a product name; give a fallback where a skill relies on sub-agents or a
  browser; name anything the skill needs (a CLI, Python, an account) in `compatibility`. A skill that only works on
  one host says so in `compatibility` and the README marks it.
- Paths in a skill are relative to that skill's folder. Refer to another skill by its name, not by a path.
- Tests for skill scripts live in `tests/<skill>/`, not inside the skill, so they don't ship.

## Plugins and catalogs

- Each plugin is `plugins/<plugin>/` with a `plugin.json` (Agent Plugins format) and a `skills/` folder. Its
  marketplace entry's `source` is `./plugins/<plugin>`, with no `skills` list and no `strict`.
- After changing `.claude-plugin/marketplace.json`, run `python3 scripts/build_catalogs.py` to regenerate the Codex
  (`.agents/plugins/`) and Grok Build (`.cursor-plugin/`) catalogs. Never edit those by hand.
- Leave `version` out of every catalog entry and `plugin.json`. Without it, installs track commits.

## Branches and releases

- `dev` is the integration branch. Commit and push all skill work there, never straight to `main`. Beta machines
  add `kost-labs/skills#dev`, so a push to `dev` reaches them on their next marketplace update.
- `main` is the release channel. Machines that add plain `kost-labs/skills` follow it.
- To release: merge `dev` into `main` (fast-forward when possible), then publish a GitHub release tagged `vX.Y.Z` on
  that `main` commit. Publishing the release attaches one zip per skill for upload-only apps.
- Bump the major for a removed or renamed skill or plugin, the minor for a new skill, the patch for fixes.
- Both channels use the marketplace name `kostlabs`, so a machine holds one channel at a time.
- When removing or renaming a plugin, add it to a `renames` map in `marketplace.json` instead of just deleting it,
  so existing Claude Code installs migrate rather than break. A renamed skill gets a note in the release.

## Before committing

```bash
python3 scripts/build_catalogs.py --check
python3 scripts/lint_skills.py
python3 -m pytest -q tests
claude plugin validate . --strict
scripts/smoke_test.sh   # when you have the agent CLIs; CI runs it on every push
```

When an instruction here conflicts with the existing repo or a passing check, the repo wins; say which
instruction looks stale.
