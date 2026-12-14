# Hosts: catalog files, manifests and commands

Checked December 2026 against each host's docs, with real installs where marked *tested*. Hosts change quickly:
re-check the docs and re-run a test install before relying on a line here.

## Contents
- [Which file each host reads](#which-file-each-host-reads)
- [Agent Plugins plugin.json](#agent-plugins-pluginjson)
- [Codex catalog](#codex-catalog-agentspluginsmarketplacejson)
- [Grok Build catalog](#grok-build-catalog-cursor-pluginmarketplacejson)
- [Install and update commands](#install-and-update-commands)
- [Upload-only apps](#upload-only-apps)

## Which file each host reads

| Host | Catalog it reads | Plugin manifest it reads | Skills folders it scans |
|---|---|---|---|
| Claude Code | `.claude-plugin/marketplace.json` | `<plugin>/.claude-plugin/plugin.json` (optional) | `<plugin>/skills/`, `.claude/skills/`, `~/.claude/skills/` |
| OpenAI Codex | `.agents/plugins/marketplace.json`; `.claude-plugin/marketplace.json` as legacy | root `plugin.json` (portable), `.codex-plugin/plugin.json` as fallback | `<plugin>/skills/`, `.agents/skills/` |
| GitHub Copilot CLI | `.claude-plugin/marketplace.json` | root `plugin.json` first, then `.claude-plugin/plugin.json` | `<plugin>/skills/`, `.github/skills/`, `.agents/skills/` |
| Grok Build (was Cursor) | `.cursor-plugin/marketplace.json` | `.cursor-plugin/plugin.json`; root `plugin.json` accepted | `<plugin>/skills/`, `.agents/skills/`, `.cursor/skills/`, `.claude/skills/` |
| Gemini CLI | none for skills (extensions use `gemini-extension.json` at a repo root) | none | `~/.gemini/skills/`, `.gemini/skills/`, `.agents/skills/` |
| npx skills (vercel-labs) | reads `.claude-plugin/marketplace.json` to group skills | none | any `skills/<name>/SKILL.md` in the repo |

Inside a plugin folder every host above finds skills the same way: each subfolder of `skills/` holding a
`SKILL.md` is one skill. A `skills` field in a manifest replaces that discovery on Grok Build, so leave it out.

## Agent Plugins plugin.json

The shared manifest (agent-plugins.org, v1.0) used by Codex, Copilot CLI and Grok Build. Put it at the plugin
folder's root:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "toolkit-a",
  "description": "One line on what the plugin is for.",
  "author": { "name": "Your Name" },
  "license": "MIT",
  "repository": "https://github.com/you/your-skills"
}
```

`name` is kebab-case and must match the catalog entry. Add `version` only if you bump it on every release.

## Codex catalog (.agents/plugins/marketplace.json)

```json
{
  "name": "your-marketplace",
  "interface": { "displayName": "Your Skills" },
  "plugins": [
    {
      "name": "toolkit-a",
      "source": { "source": "local", "path": "./plugins/toolkit-a" },
      "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
      "category": "Productivity"
    }
  ]
}
```

`source.path` is relative to the repo root, not to `.agents/plugins/`. `policy` and `category` are required. Other
source types: `url` (repo root is the plugin), `git-subdir` (`url`, `path`, optional `ref` or `sha`), `npm`.

## Grok Build catalog (.cursor-plugin/marketplace.json)

```json
{
  "name": "your-marketplace",
  "owner": { "name": "Your Name" },
  "metadata": { "description": "What the marketplace holds." },
  "plugins": [
    { "name": "toolkit-a", "source": "./plugins/toolkit-a", "description": "One line." }
  ]
}
```

Grok Build merges a plugin's own `.cursor-plugin/plugin.json` over the entry when one exists.

## Install and update commands

| Host | Add the marketplace | Install one plugin | Update | Confirm |
|---|---|---|---|---|
| Claude Code (*tested*) | `claude plugin marketplace add owner/repo` (`#branch` for a channel) | `claude plugin install <plugin>@<marketplace>` | `claude plugin marketplace update <marketplace>` | `claude plugin list` |
| Codex (*tested*) | `codex plugin marketplace add owner/repo` | `codex plugin add <plugin>@<marketplace>` | `codex plugin marketplace upgrade` | `codex plugin list` |
| Copilot CLI (*tested*) | `copilot plugin marketplace add owner/repo` | `copilot plugin install <plugin>@<marketplace>` | `copilot plugin update <plugin>` | `copilot plugin list` |
| Gemini CLI (*tested*) | n/a | `gemini skills install https://github.com/owner/repo --path plugins/<plugin>/skills/<skill>` | install again | `gemini skills list` |
| Any agent (*tested*) | n/a | `npx skills add owner/repo --skill <skill> -a <agent>` | `npx skills update` | `npx skills list` |
| Grok Build | in the app's plugin marketplace (GitHub import) | from the marketplace | from the marketplace | the app's skills list |

`npx skills` sends anonymous telemetry unless `DISABLE_TELEMETRY=1` is set. With several `-a` agents it keeps one
copy in `.agents/skills/` and links it into hosts that don't read that folder.

## Upload-only apps

Claude.ai (with code execution on), ChatGPT (Business, Enterprise, Edu and Healthcare plans) and the Gemini app take
a skill as an uploaded zip of the skill folder. Publish one zip per skill on each release so users can download it.
