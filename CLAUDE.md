# KostLabs Skills

One `SKILL.md` source per skill under `skills/<name>/`, grouped into plugins by `.claude-plugin/marketplace.json`
(marketplace name `kostlabs`). See `README.md` for the plugin table and the rules a skill must meet.

## Branches and releases

- `dev` is the integration branch. Commit and push all skill work there, never straight to `main`. Beta machines
  add `kost-labs/skills#dev`, so a push to `dev` reaches them on their next marketplace update.
- `main` is the release channel. Machines that add plain `kost-labs/skills` follow it.
- To release: merge `dev` into `main` (fast-forward when possible), then tag that `main` commit `vX.Y.Z` and push
  the tag. Tags are records of what shipped; installs follow the branch, not the tag, because a tag never moves.
- Bump the major for a removed or renamed skill or plugin, the minor for a new skill, the patch for fixes.
- Leave `version` out of `marketplace.json` entries and any `plugin.json`. Without it, installs track commits; with
  it, users stay on their cached copy until the string changes.
- Both channels use the marketplace name `kostlabs`, so a machine holds one channel at a time.
- When removing or renaming a plugin, add it to a `renames` map in `marketplace.json` instead of just deleting it,
  so existing installs migrate rather than break.

## Before committing

Run `claude plugin validate . --strict`.

When an instruction here conflicts with the existing repo or a passing validation, the repo wins; say which
instruction looks stale.
