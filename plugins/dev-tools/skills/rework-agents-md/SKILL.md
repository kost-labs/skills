---
name: rework-agents-md
description: Use when auditing, trimming, restructuring or fixing a repository's agent instruction files — AGENTS.md first, plus the host files that sit beside it (CLAUDE.md, GEMINI.md, .github/copilot-instructions.md, .github/instructions/, .claude/rules/, AGENTS.override.md) or the user-level ones (~/.codex/AGENTS.md, ~/.claude/CLAUDE.md, ~/.gemini/GEMINI.md). Triggers include "rework my AGENTS.md", "my CLAUDE.md is stale/too long", "make my agent rules work in Codex/Copilot/Gemini too", "audit AGENTS.md against the repo", or noticing the file asserts things that are no longer true. Grounds itself in each host's live docs, verifies every claim against the actual repo, makes AGENTS.md the single source, and moves path-specific content into path-scoped rules rather than deleting it.
compatibility: Any agent that can read and edit files and run shell commands. Web access to fetch each host's current docs is strongly recommended.
---

# Reworking a repository's AGENTS.md

The user may name a scope. `audit` means report findings and stop, changing nothing. A directory path means treat that directory as the repo root (monorepos). `global` means the user-level files (`~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md` and `~/.claude/rules/`, `~/.gemini/GEMINI.md`); these load in every session of every project, so the bar for keeping a line is higher. No scope means a full rework at the current working directory.

The goal is **adherence, not brevity**. A shorter file is the means: past roughly 200 lines, real rules get lost in the noise and agents start ignoring them. Some hosts also stop reading at a size cap (Codex: 32 KiB across all files by default). Cutting content that earns its place makes the file worse, not better.

The target shape: **one `AGENTS.md` holds every shared rule**, and each host gets only the smallest add-on it needs to read it. Work the phases in order and show findings at each one. Do not skip to rewriting.

## Phase 1 — Ground yourself in current guidance

Fetch the docs for every host the user or the repo uses (look for `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/`, `.codex/` to tell). Do not work from memory; these change often. **If the docs contradict anything in this skill, follow the docs and say so.**

- [ ] AGENTS.md format: https://agents.md
- [ ] Codex: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- [ ] Claude Code: https://code.claude.com/docs/en/memory and https://code.claude.com/docs/en/best-practices
- [ ] GitHub Copilot: https://docs.github.com/en/copilot/reference/custom-instructions-support and https://code.visualstudio.com/docs/agent-customization/custom-instructions
- [ ] Gemini CLI: https://geminicli.com/docs/cli/gemini-md/
- [ ] Grok Build: https://docs.grok.com/build/agents-window/rules

What each host reads, as of December 2026 (re-check against the docs above):

| Host | Reads AGENTS.md? | Add-on needed | Path-scoped rules | See what loaded |
|---|---|---|---|---|
| Codex | Yes, root down to the working directory, one file per folder; `AGENTS.override.md` wins in its folder | None | Nested `AGENTS.md` in the subfolder | Ask it to list its instruction sources, or check the session log |
| Claude Code | Only when there is no `CLAUDE.md` | A `CLAUDE.md` whose first line is `@AGENTS.md`, with Claude-only notes below it | `.claude/rules/*.md` with `paths:` frontmatter | `/memory`, `/context` |
| Copilot CLI and cloud agent | Yes (also reads `CLAUDE.md` and `GEMINI.md`) | None | `.github/instructions/*.instructions.md` with `applyTo:` | `/instructions` in the CLI |
| Copilot in VS Code | Yes | None | `.github/instructions/*.instructions.md` with `applyTo:` | Chat's references list |
| Gemini CLI | Only if configured | `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}` in `.gemini/settings.json`, or a `GEMINI.md` that says `@AGENTS.md` | Nested files in subfolders | `/memory show` |
| Grok Build (formerly Cursor) | Yes, root and subfolders | None | `.cursor/rules/*.mdc` with `globs:` | Customize, then Rules |

## Phase 2 — Audit the current files against reality

Read every instruction file the repo has, not just one. Verify each factual claim against the repo and report what's wrong *before* fixing anything. In order of how much damage each does:

1. **Claims about project state** — "there is no code yet," "X isn't built," "no tests exist." These rot silently, and they are the first thing every session reads, so one stale line misleads every future run. Check them against `git log`, the file tree, and the build config.
2. **Named commands, scripts, paths, tools** — check each against `package.json` / `Makefile` / `pyproject.toml` / `Cargo.toml` / the tree. Flag anything renamed or gone. Run the check commands, don't just read them: a typecheck can exit 0 while checking nothing (e.g. `npx tsc --noEmit` against a root tsconfig with no files of its own).
3. **Counts and ordinals** — "the fifth gate," "three test tiers," "seven docs." Recount.
4. **Workflows since automated, changed, or abandoned.**
5. **References to agents, skills, plugins, MCP servers and tools that aren't installed.** Check each name against what the host lists (for example `claude plugin list`, `codex plugin list`, `copilot plugin list`, `gemini skills list`). A rule that says "use the X agent" when X doesn't exist makes the agent silently improvise.
6. **Drift between files** — the same rule worded differently in `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and `.github/copilot-instructions.md`, or a rule in one file that another contradicts. Hosts that read several of these concatenate them, so contradictions get resolved arbitrarily.

Then look for what's **missing**. The most common gap by far is a commands section: build, test, lint, typecheck, and the real "is this good to ship" command. If those are buried in prose or absent, that's a finding even though nothing is wrong.

Report as a list of concrete corrections. If the scope is `audit`, stop here.

## Phase 3 — Decide what stays in AGENTS.md

Apply this test to every line: **"would removing this cause an agent to make a mistake?"** If not, cut it.

| Keep | Cut |
|---|---|
| Commands an agent can't guess | Anything derivable by reading the code |
| Conventions that differ from tool defaults | Standard language conventions |
| Testing instructions and preferred runners | Detailed API docs (link instead) |
| Repo etiquette — branch naming, PR rules | Information that changes frequently |
| Architectural decisions specific to this project | Long explanations or tutorials |
| Environment quirks, required env vars | File-by-file descriptions of the tree |
| Non-obvious gotchas, and *why* they exist | "Write clean code"-tier advice |

Bias toward keeping anything that reads like a **scar**: a bug post-mortem, "we tried X and it broke," the reasoning behind a choice that looks wrong at first glance. That is the content an agent cannot reconstruct from the code.

Shared rules go in `AGENTS.md`. A rule stays in a host file only if it is about that host (its hooks, its permission settings, its commands).

Write each kept instruction so it is followed:

- **Give the reason** in the same line or the next ("use pnpm — npm breaks the workspace links"). A rule with its reason survives edge cases a bare order doesn't.
- **State it directly.** Prefer "Run `make check` before committing" over "If you are about to commit, consider running checks"; conditional phrasing is followed less often.
- **No emphasis inflation.** Strip ALL-CAPS, "CRITICAL", "MUST", stacked bold. If a line keeps needing emphasis, it is a hard requirement: move it to enforcement (below), not louder prose.
- **Name no single agent.** Write "the agent", not a product name, so every host reads the rule as meant for it.
- **Add a precedence line** if the file has none: *"When an instruction here conflicts with the existing code or passing tests, the code and tests win; say which instruction looks stale."*

## Phase 4 — Move path-specific content out of the root file

Anything that only matters in one part of the tree does not belong in the root file. Pick the mechanism by which hosts the repo uses:

- **Every host:** a nested `AGENTS.md` in that folder (`tests/AGENTS.md`). Codex, Copilot and Grok Build read it when working there. Claude Code reads a nested `CLAUDE.md`, so add one there with `@AGENTS.md` if Claude Code is in use.
- **Claude Code:** `.claude/rules/<topic>.md` with `paths:` frontmatter, which loads only when matching files are touched.
- **Copilot:** `.github/instructions/<topic>.instructions.md` with `applyTo:` frontmatter.

```markdown
---
paths:          # .claude/rules; use applyTo: "tests/**" for .github/instructions
  - "tests/**"
---

# Tests

...
```

- Group by **where the rule applies**, not by subject. One file per area, descriptive filename. If two hosts need the same scoped rule, keep the text in one place (the nested `AGENTS.md`) and point to it, rather than copying it.
- `@path` imports (Claude Code, Gemini CLI) do **not** save context; imported files load at launch regardless. Imports are for organization.
- Task-specific procedures the user invokes deliberately belong in a **skill**, not a rule.
- Anything that must happen every time with zero exceptions belongs in **enforcement**, not prose; instruction files are advisory. Options: CI checks, a git pre-commit hook, or a host's own hooks and permission settings (for example Claude Code's `permissions.deny` in `.claude/settings.json`). Propose it; don't build it unasked.

## Phase 5 — Write it

- [ ] `AGENTS.md` **under 200 lines**, and all instruction files together under 32 KiB. Report before/after counts.
- [ ] Headers, bullets, tables. No dense multi-paragraph prose.
- [ ] Specific and checkable — "run `npm test` before committing," not "test your changes."
- [ ] Host add-ons are minimal. `CLAUDE.md` starts with `@AGENTS.md`; `GEMINI.md` is either absent (with `context.fileName` set) or starts with `@AGENTS.md`. `.github/copilot-instructions.md` is only needed for Copilot code review in VS Code, which reads nothing else; keep it to a pointer and the review-specific rules.
- [ ] No contradictions between the root file, nested files, host add-ons and scoped rules.
- [ ] **Preserve auto-generated blocks verbatim**, comment markers included (e.g. `<!-- BEGIN:nextjs-agent-rules -->`). Tools rewrite these; editing them only dirties the tree.
- [ ] It names the branch to integrate on (e.g. "work on `main`" or "develop on `dev`, promote to `main`"), checked against `git branch -r` and the default branch. Agents otherwise guess, and push to the wrong branch.
- [ ] File names are exact: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`. A lowercase name loads only on case-insensitive filesystems (macOS), so Linux machines and CI never see it; fix it with `git mv`.
- [ ] If `.gitignore` ignores `.claude/`, `.github/` or `.gemini/`, the rule files won't be committed: change it to, for example, `.claude/*` plus `!.claude/rules/`.
- [ ] Date any state snapshot that can't be avoided, and point at the live source (`git log`, a plans directory) so the next drift is self-correcting.

## Phase 6 — Verify

- [ ] Run the repo's verification command (tests / lint / typecheck) and show the output.
- [ ] Watch for lint or grep gates that scan comments or markdown — a rules file quoting a forbidden pattern can trip its own gate.
- [ ] Report what moved where, and call out anything **compressed** rather than moved.
- [ ] For each host in use, tell the user how to confirm the rules load in a fresh session (last column of the Phase 1 table).
- [ ] Suggest a pruning loop: lines that never change behaviour are cost without benefit. When a rule is in doubt, test the task with and without it and keep only what measurably helps.

## Hard constraints

- **Relocate, don't delete.** Path-specific content goes to a scoped rule; background and reasoning go to `docs/` with a link from the root file. Deleting hard-won knowledge to hit a line count is the failure this skill exists to prevent.
- **One source.** Never keep the same rule in two files; point one at the other.
- **Never invent commands or file paths.** Every command in the rewritten files must be one you have read out of a config file or run successfully.
- **Do not commit unless the user asks.**

## Sources

- AGENTS.md: https://agents.md
- Codex — Custom instructions with AGENTS.md: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Claude Code — How Claude remembers your project: https://code.claude.com/docs/en/memory
- Claude Code — Best practices: https://code.claude.com/docs/en/best-practices
- GitHub Copilot — Custom instructions support: https://docs.github.com/en/copilot/reference/custom-instructions-support
- VS Code — Custom instructions: https://code.visualstudio.com/docs/agent-customization/custom-instructions
- Gemini CLI — GEMINI.md files: https://geminicli.com/docs/cli/gemini-md/
- Grok Build — Rules: https://docs.grok.com/build/agents-window/rules
