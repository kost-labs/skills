# Compatibility results

## Install test, December 14, 2026

Each plugin was installed from a local copy of the `dev` branch into a throwaway home folder, and the skills that
arrived were counted against the plugin's `skills/` folder (`scripts/smoke_test.sh`).

| Host | Version | author (6) | medical-imaging (2) | regulated-software (3) | training (1) | dev-tools (4) | clinical (26) | creative (2) |
|---|---|---|---|---|---|---|---|---|
| Claude Code | 2.1.346 | 6 | 2 | 3 | 1 | 4 | 26 | 2 |
| Codex CLI | 0.177.4 | 6 | 2 | 3 | 1 | 4 | 26 | 2 |
| Copilot CLI | 1.0.125 | 6 | 2 | 3 | 1 | 4 | 26 | 2 |
| Gemini CLI | 0.73.0 | 6 | 2 | 3 | 1 | 4 | 26 | 2 |
| npx skills | 1.11.0 | all 44 skills into `.agents/skills` | | | | | | |

`claude plugin validate . --strict` passed. All 44 skills pass `scripts/lint_skills.py`.

Before this layout (every plugin's source was the repo root), Codex and Copilot CLI installed all 42 skills then on
`main` for any one plugin, because they ignore the Claude catalog's per-plugin `skills` list.

## Not install-tested

- **Grok Build:** `.cursor-plugin/marketplace.json` follows its published format and each plugin has a root
  `plugin.json`, which its docs accept. No Grok Build client was available to test.
- **VS Code and Visual Studio Copilot, OpenCode, Amp, Cline and other `npx skills` targets:** the installer was
  tested; each host's loading of the copied skills was not.
- **Claude.ai, ChatGPT and the Gemini app:** zips are attached to each GitHub release; uploads were not tested.

## Skills with limits

| Skill | Limit |
|---|---|
| rework-claude-md | Claude Code only (uses `$ARGUMENTS` and Claude Code's memory files) |
| flipbook-reader | Needs a shell, Python 3 with Pillow, and the Vercel and GitHub CLIs to deploy |
| fda-510k-audit | Needs a shell and Python 3.9+ to map the codebase |
| adobe-firefly | Generating needs a Firefly plan and a browser tool, API keys or Adobe's MCP |
