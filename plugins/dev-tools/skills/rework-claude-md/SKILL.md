---
name: rework-claude-md
description: Use when auditing, trimming, restructuring or fixing a repository's CLAUDE.md or AGENTS.md, or the user-level ~/.claude/CLAUDE.md and ~/.claude/rules — including "rework my CLAUDE.md", "my CLAUDE.md is stale/too long", "split this into .claude/rules", "audit CLAUDE.md against the repo", or after noticing the file asserts things that are no longer true. Grounds itself in the live Claude Code memory docs, verifies every claim against the actual repo, and moves path-specific content into path-scoped rules rather than deleting it.
compatibility: Claude Code only. Reads the live Claude Code memory docs and uses its CLAUDE.md, .claude/rules and $ARGUMENTS conventions; other agents can follow it by hand for an AGENTS.md.
---

# Reworking a repository's CLAUDE.md

`$ARGUMENTS` may name a scope. `audit` means report findings and stop, changing nothing. A directory path means treat that directory as the repo root (monorepos). `global` means the user-level files: `~/.claude/CLAUDE.md`, its `@imports`, and `~/.claude/rules/` (these load in every session of every project, so the bar for keeping a line is higher, and `paths:` globs there resolve against each session's working directory). Empty means full rework at the current working directory.

The goal is **adherence, not brevity**. A shorter file is the means: past roughly 200 lines, real rules get lost in the noise and Claude starts ignoring them. Cutting content that earns its place makes the file worse, not better.

Work the phases in order and show findings at each one. Do not skip to rewriting.

## Phase 1 — Ground yourself in current guidance

- [ ] Fetch https://code.claude.com/docs/en/memory
- [ ] Fetch https://code.claude.com/docs/en/best-practices

Do not work from memory. Path-scoped `.claude/rules/`, the 200-line target, and `/doctor prompt-audit` (checks instruction files for drift and contradictions) are recent enough to postdate most training data. **If the docs contradict anything in this skill, follow the docs and say so** — this skill is a snapshot and the docs are live.

## Phase 2 — Audit the current file against reality

Verify every factual claim against the repo and report what's wrong *before* fixing anything. In order of how much damage each does:

1. **Claims about project state** — "there is no code yet," "X isn't built," "no tests exist." These rot silently, and they are the first thing every session reads, so one stale line misleads every future run. Check them against `git log`, the file tree, and the build config.
2. **Named commands, scripts, paths, tools** — check each against `package.json` / `Makefile` / `pyproject.toml` / `Cargo.toml` / the tree. Flag anything renamed or gone. Run the check commands, don't just read them: a typecheck can exit 0 while checking nothing (e.g. `npx tsc --noEmit` against a root tsconfig with no files of its own).
3. **Counts and ordinals** — "the fifth gate," "three test tiers," "seven docs." Recount.
4. **Workflows since automated, changed, or abandoned.**
5. **References to agents, skills, plugins, MCP servers and tools that aren't installed.** Check each name against `~/.claude/agents/`, `.claude/agents/`, the session's skill list, `claude plugin list` and `claude mcp list`. A rule that says "use the X agent" when X doesn't exist makes Claude silently improvise.

Then look for what's **missing**. The most common gap by far is a commands section: build, test, lint, typecheck, and the real "is this good to ship" command. If those are buried in prose or absent, that's a finding even though nothing is wrong.

Report as a list of concrete corrections. If `$ARGUMENTS` is `audit`, stop here.

## Phase 3 — Decide what stays in the root file

Apply the test from the docs to every line: **"would removing this cause Claude to make a mistake?"** If not, cut it.

| Keep | Cut |
|---|---|
| Commands an agent can't guess | Anything derivable by reading the code |
| Conventions that differ from tool defaults | Standard language conventions |
| Testing instructions and preferred runners | Detailed API docs (link instead) |
| Repo etiquette — branch naming, PR rules | Information that changes frequently |
| Architectural decisions specific to this project | Long explanations or tutorials |
| Environment quirks, required env vars | File-by-file descriptions of the tree |
| Non-obvious gotchas, and *why* they exist | "Write clean code"-tier advice |

Bias toward keeping anything that reads like a **scar**: a bug post-mortem, "we tried X and it broke," the reasoning behind a choice that looks wrong at first glance. That is exactly what the docs say to preserve, and it is the content an agent cannot reconstruct from the code.

Write each kept instruction so it is followed:

- **Give the reason** in the same line or the next ("use pnpm — npm breaks the workspace links"). Most instruction files give none, and a rule with its reason survives edge cases a bare order doesn't.
- **State it directly.** Prefer "Run `make check` before committing" over "If you are about to commit, consider running checks"; conditional phrasing is followed less often.
- **No emphasis inflation.** Strip ALL-CAPS, "CRITICAL", "MUST", stacked bold. If a line keeps needing emphasis, it is a hard requirement: move it to enforcement (below), not louder prose.
- **Add a precedence line** if the file has none: *"When an instruction here conflicts with the existing code or passing tests, the code and tests win; say which instruction looks stale."* Instruction files go stale; this stops an agent from bending working code to match an outdated line.

## Phase 4 — Move path-specific content into `.claude/rules/`

Anything that only matters in one part of the tree does not belong in the root file. Create `.claude/rules/<topic>.md` with `paths:` frontmatter so it loads only when Claude touches matching files:

```markdown
---
paths:
  - "tests/**"
  - "src/db/**"
---

# Topic

...
```

- Group by **where the rule applies**, not by subject. One file per area, descriptive filename.
- `@path` imports do **not** save context — imported files load at launch regardless. Imports are for organization; rules are what actually reduces per-session load.
- Task-specific procedures the user invokes deliberately belong in a **skill**, not a rule.
- Anything that must happen every time with zero exceptions belongs in **enforcement**, not prose — CLAUDE.md is advisory. Pick the mechanism: a **hook** (formatting, a `Stop` hook that runs tests, secret scans), a **permission rule** (`permissions.deny` / `ask` in `.claude/settings.json` — deny holds in every mode, ask still prompts in auto mode), or the **sandbox**. Propose it; don't build it unasked.

## Phase 5 — Write it

- [ ] Root file **under 200 lines**. Report before/after counts.
- [ ] Headers, bullets, tables. No dense multi-paragraph prose.
- [ ] Specific and checkable — "run `npm test` before committing," not "test your changes."
- [ ] No contradictions between the root file, the new rules, and any nested CLAUDE.md. Conflicting instructions get resolved arbitrarily.
- [ ] **Preserve auto-generated blocks verbatim**, comment markers included (e.g. `<!-- BEGIN:nextjs-agent-rules -->`). Tools rewrite these; editing them only dirties the tree.
- [ ] Use block-level HTML comments for maintainer notes — they're stripped before the file enters context, so they're free.
- [ ] If the repo has `AGENTS.md`, don't duplicate it. Claude reads `AGENTS.md` on its own only when there is no `CLAUDE.md`; once a `CLAUDE.md` exists it must say `@AGENTS.md` or AGENTS.md is ignored. Put shared content in AGENTS.md (other agents read it) and only Claude-specific content below the import.
- [ ] It names the branch to integrate on (e.g. "work on `main`" or "develop on `dev`, promote to `main`"), checked against `git branch -r` and the GitHub default branch. Agents otherwise guess, and push to the wrong branch.
- [ ] The file must be named exactly `CLAUDE.md`. A lowercase `claude.md` loads only on case-insensitive filesystems (macOS), so Linux machines and CI never see it; fix it with `git mv`.
- [ ] If `.gitignore` ignores `.claude/`, rule files won't be committed: change it to `.claude/*` plus `!.claude/rules/`.
- [ ] Date any state snapshot that can't be avoided, and point at the live source (`git log`, a plans directory) so the next drift is self-correcting.

## Phase 6 — Verify

- [ ] Run the repo's verification command (tests / lint / typecheck) and show the output.
- [ ] Watch for lint or grep gates that scan comments or markdown — a rules file quoting a forbidden pattern can trip its own gate. This is a real failure mode, not a hypothetical.
- [ ] Report what moved where, and call out anything **compressed** rather than moved.
- [ ] Tell the user to confirm with `/context` in a fresh session, after touching a file matching a rule's `paths`.
- [ ] Suggest a pruning loop: lines that never change behaviour are cost without benefit. When a rule is in doubt, test the task with and without it (or use `claude plugin eval` for skills) and keep only what measurably helps.

## Hard constraints

- **Relocate, don't delete.** Path-specific content goes to a rule; background and reasoning go to `docs/` with a link from the root file. Deleting hard-won knowledge to hit a line count is the failure this skill exists to prevent.
- **Never invent commands or file paths.** Every command in the rewritten file must be one you have read out of a config file or run successfully.
- **Do not commit unless the user asks.**

## Sources

- Claude Code — How Claude remembers your project: https://code.claude.com/docs/en/memory
- Claude Code — Best practices: https://code.claude.com/docs/en/best-practices
