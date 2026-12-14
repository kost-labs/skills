# KostLabs Skills

44 agent skills for writing, clinical work, medical imaging, regulated software, workplace training, developer
tooling and creative work, in the open [Agent Skills](https://agentskills.io/specification) `SKILL.md` format. One
copy of each skill installs on Claude Code, OpenAI Codex, GitHub Copilot CLI, Gemini CLI and any agent that
`npx skills` supports.

## Where it works

Every host marked **Tested** had each plugin installed from this repo and was checked to get exactly that plugin's
skills (see [docs/compatibility.md](docs/compatibility.md) for versions and dates). CI repeats that test on every push.

| Host | Status | How skills arrive |
|---|---|---|
| Claude Code | Tested | Plugin marketplace |
| OpenAI Codex CLI | Tested | Plugin marketplace |
| GitHub Copilot CLI | Tested | Plugin marketplace |
| Gemini CLI | Tested | `gemini skills install` |
| Any agent `npx skills` supports (Cursor, OpenCode, Amp, Cline and more) | Tested | Copies into the agent's skills folder |
| Grok Build (formerly Cursor) | Catalog included, not yet install-tested | Plugin marketplace, or `npx skills -a grok` |
| VS Code and Visual Studio Copilot | Not tested | Reads `.agents/skills` in a project, so `npx skills add ... -a github-copilot` works there |
| Claude.ai, ChatGPT, Gemini app | Upload | Download a skill's zip from the latest [release](https://github.com/kost-labs/skills/releases) and upload it in the app's skills settings |

ChatGPT offers skill uploads only on Business, Enterprise, Edu and Healthcare plans. grok.com has no published
skill file format yet, so these skills can't be installed there.

## Install

The marketplace is named `kostlabs`. Install whole plugins (groups of skills, listed under [Skills](#skills)) or,
with `npx skills` and Gemini CLI, single skills.

**Claude Code**
```bash
claude plugin marketplace add kost-labs/skills
claude plugin install clinical@kostlabs
```

**OpenAI Codex**
```bash
codex plugin marketplace add kost-labs/skills
codex plugin add clinical@kostlabs
```

**GitHub Copilot CLI**
```bash
copilot plugin marketplace add kost-labs/skills
copilot plugin install clinical@kostlabs
```

**Gemini CLI** (one skill, or a whole plugin's `skills` folder)
```bash
gemini skills install https://github.com/kost-labs/skills --path plugins/clinical/skills/depression-screening
```

**Any agent with `npx skills`**
```bash
npx skills add kost-labs/skills --list                       # see every skill
npx skills add kost-labs/skills --skill dicom-expert -a codex -a cursor -a gemini-cli
```
`npx skills` sends anonymous usage data unless `DISABLE_TELEMETRY=1` is set.

**Grok Build:** add `kost-labs/skills` as a plugin marketplace in the app, or use `npx skills ... -a grok`.

### Updates

| Host | Update |
|---|---|
| Claude Code | `claude plugin marketplace update kostlabs` (or turn on auto-update for `kostlabs` in `/plugin`) |
| Codex | `codex plugin marketplace upgrade` |
| Copilot CLI | `copilot plugin update <plugin>` |
| Gemini CLI | run the install command again |
| npx skills | `npx skills update` |

### Release and beta channels

- **Release:** the commands above follow `main`. Each release is a GitHub release tagged `vX.Y.Z`.
- **Beta:** add `kost-labs/skills#dev` instead (Claude Code, Codex and Copilot CLI) to follow the `dev` branch, where
  new skills land first. Both channels are named `kostlabs`, so a machine holds one at a time: remove the
  `kostlabs` marketplace before switching.

### Using a skill

Skills load on their own when a request matches their description, or you can ask for one by name ("use the
dicom-expert skill"). To confirm an install, ask the agent to list its skills, or run `claude plugin list`,
`codex plugin list`, `copilot plugin list`, `gemini skills list` or `npx skills list`.

## Skills

"Needs" lists anything beyond a chat with the agent. Every skill works on every tested host.

### author (6)
| Skill | What it does | Needs |
|---|---|---|
| avoid-ai-writing | Finds and rewrites AI writing patterns | |
| character-archetypes | Names, audits and balances character archetypes | Best with fiction-workshop |
| fiction-workshop | Story bible, chapter edits and reader testing for fiction | |
| narrative-nonfiction | Self-help, memoir and guide books with story arcs | |
| prose-mechanics | Sentence-level audits of stable drafts | |
| story-structure | Maps and audits a novel's plot structure | Best with fiction-workshop |

### clinical (26)
Screening instruments, calculators, intake and documentation: anxiety-screening, bipolar-risk-interview,
cardiovascular-risk, clinical-documentation, cognitive-concerns-intake, critical-care-severity, depression-screening,
distress-screening, eating-risk-checklist, emergency-decision-rules, functional-impairment-interview,
geriatric-assessment, intake-interview, medication-calculators, motivation-assessment, opioid-mme-calculator,
pediatrics-calculators, primary-care-calculators, renal-metabolic-calculators, sleep-diary, substance-screening,
suicide-screening, trauma-screening, treatment-planning, ultra-brief-screening, wellbeing-screening.

These support trained clinicians. They don't diagnose, and their output needs clinical review. Several reproduce
third-party instruments under their own terms (see [THIRD_PARTY.md](THIRD_PARTY.md)).

### medical-imaging (2)
| Skill | What it does | Needs |
|---|---|---|
| dicom-expert | DICOM data, tags, networking and tooling | |
| orthanc-expert | The Orthanc DICOM server: config, REST API, plugins | |

### regulated-software (3)
| Skill | What it does | Needs |
|---|---|---|
| fda-510k-audit | Audits a device-software codebase for 510(k) readiness | Shell, Python 3.9+ |
| design-history-authoring | IEC 62304, ISO 14971 and FDA software documents | |
| owasp-aisvs | OWASP AISVS controls built into AI/ML work | |

### training (1)
| Skill | What it does | Needs |
|---|---|---|
| compliance-training-authoring | Mandated workplace compliance training | |

### dev-tools (4)
| Skill | What it does | Needs |
|---|---|---|
| skills-marketplace-manager | Packages skills as plugins for every agent host | Shell and host CLIs to test |
| rework-agents-md | Audits and restructures AGENTS.md and each host's instruction files | Shell |
| vite-to-nextjs-migration | Moves React/Vite apps to the Next.js App Router | |
| docusaurus-expert | Builds and maintains Docusaurus sites | |

### creative (2)
| Skill | What it does | Needs |
|---|---|---|
| adobe-firefly | Consistent image series with Adobe Firefly | A Firefly plan; a browser tool, API keys or Adobe's MCP to generate |
| flipbook-reader (beta) | Turns a finished book into a private page-flip site | Shell, Python 3 with Pillow, Vercel and GitHub CLIs |

## Repo layout

```
plugins/<plugin>/plugin.json                 plugin manifest (Agent Plugins format)
plugins/<plugin>/skills/<skill>/SKILL.md     one folder per skill, with references/, scripts/, assets/
.claude-plugin/marketplace.json              catalog: Claude Code, Copilot CLI (the source of truth)
.agents/plugins/marketplace.json             catalog: Codex (generated)
.cursor-plugin/marketplace.json              catalog: Grok Build (generated)
scripts/                                     catalog builder, skill lint, cross-host smoke test
tests/                                       tests for skill scripts
```

## Contributing

Rules for agents and people are in [AGENTS.md](AGENTS.md). In short: work on `dev`, keep skills to the spec
frontmatter, and run the checks before committing:

```bash
python3 scripts/build_catalogs.py && python3 scripts/lint_skills.py
claude plugin validate . --strict
scripts/smoke_test.sh        # installs each plugin on every agent CLI you have
```

## Origins

| Skills | Earlier home |
|---|---|
| author plugin (6) | `rhavekost/author-toolkit` |
| fda-510k-audit | `rhavekost/fda-501k-toolkit` (archived) |
| clinical plugin (26) | `rhavekost/clinical-toolkit` |

## License

MIT (see [LICENSE](LICENSE)), except where a skill folder carries its own license. Third-party instruments, standards
text and datasets keep their own terms: see [THIRD_PARTY.md](THIRD_PARTY.md). Notable ones:

- `avoid-ai-writing` is by Conor Bronsdon, MIT (`plugins/author/skills/avoid-ai-writing/LICENSE`).
- `flipbook-reader` bundles StPageFlip by Nodlik, MIT (`plugins/creative/skills/flipbook-reader/assets/vendor/page-flip.LICENSE`).
- `owasp-aisvs/references/requirements-*.md` and `ai-coding-tools.md` contain OWASP AISVS text, © OWASP Foundation,
  CC BY-SA 4.0 (`plugins/regulated-software/skills/owasp-aisvs/LICENSE`).
