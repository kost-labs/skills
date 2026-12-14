# Claude Code Plugin & Marketplace Schemas

Claude Code's formats. Other hosts' files are in `hosts.md`.

Verified against code.claude.com docs (marketplace reference, host-a-marketplace), December 2026. Some fields are gated on Claude Code versions (noted where the docs give a version; for the rest, check the docs); when in doubt run `claude plugin validate .` — it knows the running version's schema. Unknown keys are ignored at load time (a typo loads silently) and reported by validate as warnings.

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

Optional component-path overrides (defaults shown): `skills` (`./skills`), `commands` (`./commands`), `agents` (`./agents`), `hooks` (`./hooks/hooks.json`), `mcpServers` (`./.mcp.json`), `lspServers`; also `outputStyles`, `themes`, `userConfig`, `channels`. Only needed when deviating from the standard layout. `displayName` changes the label users see without touching `name`.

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
  "metadata": {"pluginRoot": "./plugins"}, // optional: dir that bare source names resolve under
  "renames": {                             // optional; append-only
    "old-plugin-name": "new-plugin-name",
    "retired-plugin": null
  },
  "forceRemoveDeletedPlugins": true,       // optional: uninstall plugins you drop from `plugins`
  "plugins": [ /* entries below */ ]
}
```

Also available: `$schema` (editor autocomplete, ignored at load), `metadata.description`/`metadata.version` (alternate location for those two), `allowCrossMarketplaceDependenciesOn` (marketplace names whose plugins may be installed as dependencies).

`forceRemoveDeletedPlugins: true` — at session start, a plugin installed from this marketplace that is neither listed in `plugins` nor mapped in `renames` is uninstalled from user/project/local scopes (managed-settings installs stay) and shown under **Needs attention** in `/plugin`. Pair with a `null` rename when retiring a plugin; there is no deprecation state.

`metadata.pluginRoot` bare names: with `"pluginRoot": "./plugins"`, `"source": "formatter"` resolves to `./plugins/formatter`. pluginRoot must itself be a relative path inside the marketplace; it doesn't affect sources already starting `./`; a source containing `/` (e.g. `team-a/formatter`) isn't a bare name and still needs `./`.

### renames semantics

Maps former plugin name → current name (or `null` if removed). Users with the old name enabled migrate automatically (`enabledPlugins`/`pluginConfigs` rewritten in user, project, and local scopes; managed settings can't be rewritten, so the notice recurs until an admin updates them). Chains are followed from the oldest name, must terminate at a current `plugins` name or `null`, and are validated by `claude plugin validate .`. Treat as append-only history — add a new entry per rename, never edit or delete old ones. Older Claude Code versions may not support the field (minimum version: check docs). Works only *within* a marketplace — marketplace names themselves can't redirect.

## Plugin entry fields

Required: `name`, `source`. An entry also accepts any `plugin.json` field. Optional:

- `displayName`, `description`, `author`, `homepage`, `repository`, `license`, `keywords` — display fields; an entry value beats plugin.json. Before install, Claude Code can only read plugin.json for relative-path sources, so other sources show only entry fields until installed.
- `version` — if plugin.json also sets it, plugin.json wins and validate warns; set it in one place only (see version rule).
- `category`, `tags`, `metadata` (free-form, not read by Claude Code).
- `strict` (default true: plugin.json is authoritative and entry component fields are appended; with false, an entry that declares components while plugin.json exists is a load-failing conflict).
- `relevance` — signals for org plugin suggestions (shown only when an admin lists the marketplace in `pluginSuggestionMarketplaces`).
- `defaultEnabled` (default true; false = starts disabled unless the user set it in `enabledPlugins`).
- `dependencies` — array of `"name"`, `"name@marketplace"`, or objects; ranges resolve against `<plugin>--v<version>` git tags.
- `engines` — `{"claude-code": ">=2.1.400"}` semver range; requires Claude Code v2.1.323+. Claude Code v2.0.15–v2.1.75 reject the **whole** marketplace.json if any entry has `engines` — omit it everywhere if you must support those versions.
- `headers` — HTTP headers for this entry's `archive` download (overrides same-named marketplace-source headers); v2.1.238+.
- `headersHelper` — command printing archive-download headers as one JSON object (for expiring tokens); entry must set `"strict": false`; v2.1.238+. Users accept the command on single-plugin install/update; bulk installs, dependency installs, and background auto-update refuse it.
- Component-path overrides (`skills`, `commands`, `agents`, `hooks`, `outputStyles`, `themes`). Entry `hooks` must be an inline object (a path or array passes validate but errors at load). Entry `mcpServers`/`lspServers`/`userConfig`/`channels` apply only when the plugin has no plugin.json.

## Plugin sources

| Source | Form | Notes |
|---|---|---|
| Relative path | `"./plugins/my-plugin"` | Same repo; must start `./` (or a bare name under `metadata.pluginRoot`; `"."` = root); resolved from marketplace root (not `.claude-plugin/`); no `..`; forward slashes only |
| github | `{"source": "github", "repo": "owner/repo", "ref"?: "...", "sha"?: "..."}` | `sha` wins over `ref` when both set |
| url | `{"source": "url", "url": "https://…/repo.git", "ref"?, "sha"?}` | Any git host |
| git-subdir | `{"source": "git-subdir", "url": "…", "path": "plugins/x", "ref"?, "sha"?}` | Sparse clone — right for monorepos |
| npm | `{"source": "npm", "package": "…", "version"?, "registry"?}` | Install scripts never run; git/file/alias specs and code-host tarball links refused; non-default registry must be https |
| archive | `{"source": "archive", "url": "https://….zip", "sha256"?}` | HTTPS zip; no git/npm needed on user machine; pin `sha256`; limits 256 MiB download, 120 s; min version: check docs |
| command | `{"source": "command", "command": "…", "timeout"?: 60, "mode"?: "copy"}` | Runs a command on the user's machine that prints the plugin directory's absolute path (one line, exit 0). `timeout` 1–600 s; `mode` `copy` (default; hashed, 256 MiB / 20,000-entry cap) or `link` (in place; not on Windows). Re-runs once per session; admins can disable via `disableCommandPluginSources` |

Caveat: if users add the marketplace via a direct URL to marketplace.json (not a git source), relative-path plugin sources won't resolve — git-hosted marketplaces avoid this.

## Reserved marketplace names

Name rule: letters, digits, `.`, `_`, `-`; start with a letter or digit; no `..`. Reserved (unless served from a `github`/`git` source under `github.com/anthropics/`):

- Official: `claude-code-marketplace`, `claude-code-plugins`, `claude-plugins-official`, `anthropic-marketplace`, `anthropic-plugins`, `agent-skills`, `anthropic-agent-skills`, `life-sciences`, `knowledge-work-plugins`, `claude-for-legal`, `claude-for-financial-services`, `financial-services-plugins`, `first-party-plugins`, `claude-tag-plugins`
- Community: `claude-community`, `claude-plugins-community`, `healthcare`
- Plugin directory: `anthropic-plugin-directory`, `claude-plugin-directory`

Also refused: impersonating names (e.g. `official-claude-plugins`, `claude-plugins-v2`, any non-ASCII character); another spelling of a reserved name (trailing dot, or a symbol other than `_` for `-`, e.g. `claude.code.plugins`; v2.1.280+); `inline`, `builtin`, `skills-dir`, `synced`, `claude-plugin-test`; JavaScript object member names (`constructor`, `toString`, …; v2.1.296+); anything starting `claudeai-`; and the `<owner>-<repo>` download-folder name of another registered GitHub marketplace (v2.1.290+). A registered marketplace whose name later becomes refused stops loading.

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
