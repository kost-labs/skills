# KostLabs Skills

One source of agent skills (the open [Agent Skills](https://agentskills.io/specification) `SKILL.md` format) for
Claude Code, OpenAI Codex, Cursor / Grok Build, Gemini CLI, GitHub Copilot, OpenCode and others.

## Layout

```
skills/<name>/SKILL.md            one folder per skill (+ references/, scripts/, assets/ as needed)
.claude-plugin/marketplace.json   Claude Code marketplace: skills grouped into plugins by domain
```

| Plugin | Skills |
|---|---|
| `author` | avoid-ai-writing, character-archetypes, fiction-workshop, narrative-nonfiction, prose-mechanics, story-structure |
| `medical-imaging` | dicom-expert, orthanc-expert |
| `regulated-software` | fda-510k-audit, design-history-authoring, aisvs, course-authoring |
| `dev-tools` | rework-claude-md, marketplace-manager, nextjs-migration, docusaurus-expert |
| `clinical` | 26 clinical screening, assessment and documentation skills |
| `creative` | adobe-firefly, flipbook-reader (beta) |

## Install

- **Claude Code:** `claude plugin marketplace add kost-labs/skills` then `claude plugin install <plugin>@kostlabs`
- **Codex:** `codex plugin marketplace add kost-labs/skills` (Codex reads the Claude marketplace file)
- **Any agent:** `npx skills add kost-labs/skills` (installs into each agent's skills folder; `npx skills update` to refresh)

### Release and beta channels

- **Release:** the commands above follow `main`. Each release is tagged `vX.Y.Z`.
- **Beta (Claude Code):** `claude plugin marketplace add kost-labs/skills#dev` follows the `dev` branch, where new
  skills land first. Both channels are named `kostlabs`, so a machine holds one: remove the `kostlabs` marketplace in
  `/plugin` before switching.
- **Updates:** auto-update is off by default. Run `/plugin marketplace update kostlabs`, or turn on auto-update for
  `kostlabs` under Marketplaces in `/plugin`.

## Rules for skills in this repo

- Frontmatter uses only spec fields: `name` (must equal the folder name), `description` (≤ 1024 chars, says what
  and when), optional `license`, `compatibility`, `metadata`, `allowed-tools`. Put anything else under `metadata`.
- `SKILL.md` under 500 lines; long material goes in `references/`.
- Check before committing: `claude plugin validate . --strict`.

## Origins

| Skills | Earlier home |
|---|---|
| author plugin (6) | `rhavekost/author-toolkit` |
| fda-510k-audit | `rhavekost/fda-501k-toolkit` (archived) |
| clinical plugin (26) | `rhavekost/clinical-toolkit` |

## License

MIT (see `LICENSE`), except where a skill folder carries its own license.

Third-party instruments, standards text and datasets keep their own terms: see `THIRD_PARTY.md`.

Third-party: `avoid-ai-writing` is by Conor Bronsdon, MIT (see `skills/avoid-ai-writing/LICENSE`).

`flipbook-reader/assets/vendor/page-flip.browser.js` is StPageFlip by Nodlik, MIT (see `skills/flipbook-reader/assets/vendor/page-flip.LICENSE`).

`aisvs/references/requirements-*.md` and `ai-coding-tools.md` contain OWASP AISVS text, © OWASP Foundation, CC BY-SA 4.0 (see `skills/aisvs/LICENSE`).
