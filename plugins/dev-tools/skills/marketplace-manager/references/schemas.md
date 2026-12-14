# Claude Code Plugin & Marketplace Schemas

Claude Code's formats. Other hosts' files are in `hosts.md`.

Verified against code.claude.com docs, August 2026. Some fields are gated on Claude Code versions (noted); when in doubt run `claude plugin validate .` — it knows the running version's schema.

## Contents
- [plugin.json (plugin manifest)](#pluginjson-plugin-manifest)
- [Plugin directory layout](#plugin-directory-layout)
- [marketplace.json](#marketplacejson)
- [Plugin entry fields](#plugin-entry-fields)
- [Plugin sources](#plugin-sources)
- [Reserved marketplace names](#reserved-marketplace-names)
- [Commands cheat sheet](#commands-cheat-sheet)

## plugin.json (plugin manifest)

Lives at `<plugin>/.claude-plugin/plugin.json`:

```json
{
  "name": "my-toolkit",                    // required; kebab-case; public-facing
  "description": "One-line description",
  "version": "1.3.1",                      // set it and bump it every release
  "author": {"name": "Rob Havekost", "email": "…", "url": "…"},
  "homepage": "https://github.com/…",
  "repository": "https://github.com/…",
  "license": "MIT",
  "keywords": ["fda", "audit"]
}
```

Optional component-path overrides (defaults shown): `skills` (`./skills`), `commands` (`./commands`), `agents` (`./agents`), `hooks` (`./hooks/hooks.json`), `mcpServers` (`./.mcp.json`), `lspServers`. Only needed when deviating from the standard layout.

## Plugin directory layout

```
my-toolkit/
├── .claude-plugin/plugin.json
├── skills/
│   └── my-skill/
│       ├── SKILL.md          # frontmatter: name, description
│       └── references/…
├── commands/                  # optional: flat .md slash-command files
├── agents/                    # optional: agent definition .md files
├── hooks/hooks.json           # optional
└── .mcp.json                  # optional MCP servers
```

Installed skills are namespaced: `/my-toolkit:my-skill`. Remember the cache rule: nothing may reference outside the plugin folder.

## marketplace.json

Lives at `<repo>/.claude-plugin/marketplace.json`:

```json
{
  "name": "havekost-tools",               // required; kebab-case; one-per-name per user
  "owner": {"name": "Rob Havekost", "email": "…", "url": "…"},   // required (name)
  "description": "…",
  "version": "2.0.0",                      // manifest version (optional)
  "metadata": {"pluginRoot": "./plugins"}, // optional: base dir for relative sources
  "renames": {                             // optional; v2.1.193+; append-only
    "old-plugin-name": "new-plugin-name",
    "retired-plugin": null
  },
  "plugins": [ /* entries below */ ]
}
```

Also available: `$schema` (editor autocomplete), `allowCrossMarketplaceDependenciesOn` (plugin dependency allow-list).

### renames semantics

Maps former plugin name → current name (or `null` if removed). Users with the old name enabled migrate automatically. Chains are followed (a→b, b→c), must terminate at a current `plugins` name or `null`, and are validated by `claude plugin validate .`. Treat as append-only history — never delete old entries. Older Claude Code versions ignore the field and report plugin-not-found for old names. Works only *within* a marketplace — marketplace names themselves can't redirect.

## Plugin entry fields

Required: `name`, `source`. Optional: `displayName` (v2.1.143+), `description`, `version` (pins updates — see version rule), `author`, `homepage`, `repository`, `license`, `keywords`, `category`, `tags`, `strict` (default true: plugin.json is authoritative for components), `relevance` (org-managed suggestion signals, v2.1.152+), `defaultEnabled` (v2.1.154+; false = install disabled), `metadata` (free-form, ignored by Claude Code), plus component-path overrides (`skills`, `commands`, `agents`, `hooks`, `mcpServers`, `lspServers`).

## Plugin sources

| Source | Form | Notes |
|---|---|---|
| Relative path | `"./plugins/my-plugin"` | Same repo; must start `./`; resolved from marketplace root (not `.claude-plugin/`); no `../` |
| github | `{"source": "github", "repo": "owner/repo", "ref"?: "...", "sha"?: "..."}` | `sha` wins over `ref` when both set |
| url | `{"source": "url", "url": "https://…/repo.git", "ref"?, "sha"?}` | Any git host |
| git-subdir | `{"source": "git-subdir", "url": "…", "path": "plugins/x", "ref"?, "sha"?}` | Sparse clone — right for monorepos |
| npm | `{"source": "npm", "package": "…", "version"?, "registry"?}` | |
| archive | `{"source": "archive", "url": "https://….zip", "sha256"?}` | v2.1.224+; no git/npm needed on user machine |

Caveat: if users add the marketplace via a direct URL to marketplace.json (not a git source), relative-path plugin sources won't resolve — git-hosted marketplaces avoid this.

## Reserved marketplace names

Blocked for third parties: `claude-code-marketplace`, `claude-code-plugins`, `claude-plugins-official`, `claude-plugins-community`, `claude-community`, `anthropic-marketplace`, `anthropic-plugins`, `agent-skills`, `anthropic-agent-skills`, `knowledge-work-plugins`, `life-sciences`, `claude-for-legal`, `claude-for-financial-services`, `financial-services-plugins`, `first-party-plugins`, `healthcare` — plus anything impersonating official names. Re-checked on every load.

## Commands cheat sheet

```
claude plugin validate .                 # CLI validation from marketplace/plugin root
/plugin validate .                       # same, in-session
/plugin marketplace add owner/repo       # add (github shorthand), or ./local/path or git URL
/plugin marketplace update <name>        # refresh local catalog copy
/plugin marketplace remove <name>
/plugin install my-plugin@my-marketplace
/plugin                                  # interactive browser
/reload-plugins                          # activate after install when prompted
```
