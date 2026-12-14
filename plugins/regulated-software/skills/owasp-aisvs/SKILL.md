---
name: owasp-aisvs
description: >-
  Build OWASP AISVS (AI Security Verification Standard v1.01) compliance into
  AI/ML development as it happens — not as a retrospective audit. Use this
  skill whenever the user is designing, implementing, or reviewing any
  AI-enabled feature or system: LLM integrations, RAG pipelines, vector
  databases, agents/agentic orchestration, MCP servers or clients, model
  training or fine-tuning, model deployment, prompt handling, or AI output
  processing. Also use it when the user mentions AISVS, AI security,
  prompt injection, model supply chain, LLM security review, or asks whether
  an AI design/PR/release is secure. Trigger it during design discussions and
  code reviews of AI features even when the user doesn't mention security —
  surfacing the relevant requirements early is the point of the skill.
---

# OWASP AISVS — Security Built Into AI Development

AISVS v1.01 (OWASP's AI Security Verification Standard) is a catalogue of testable, AI-specific security requirements covering the full AI lifecycle. This skill's purpose is to make those requirements part of the normal flow of design, implementation, and review — so adherence is the path of least resistance rather than a cleanup project before release.

## The standard at a glance

12 chapters, each with numbered requirements (`2.1.3` = chapter 2, section 1, requirement 3), each assigned Level 1–3. Cite as `v1.01-C2.1.3` in docs and PR comments. v1.01 (Oct 2026) keeps v1.0's numbering but adds requirements (notably in C9 and C10), retires 10.2.6, and rewords or re-levels some existing ones — always cite the version an assessment used.

| Ch | Scope | Applies when the system has… |
|---|---|---|
| C1 | Training Data Integrity & Traceability | your own training/fine-tuning data |
| C2 | Input Validation | any untrusted input reaching a model (≈ always) |
| C3 | Model Lifecycle Management & Change Control | models you version, validate, deploy, roll back |
| C4 | Infrastructure, Configuration & Deployment | AI workloads to sandbox; edge/distributed inference |
| C5 | Access Control & Identity | multi-user or multi-tenant AI resources |
| C6 | Supply Chain Security for Models | third-party models, weights, datasets, frameworks |
| C7 | Model Behavior, Output Control & Safety | model output consumed by users or systems (≈ always) |
| C8 | Memory, Embeddings & Vector Database | RAG, embeddings, persistent memory |
| C9 | Orchestration & Agentic Security | agents, tool use, multi-step autonomy |
| C10 | MCP Security | MCP servers or clients |
| C11 | Adversarial Robustness | attack-relevant models (extraction, inversion, evasion) |
| C12 | Monitoring, Logging & Anomaly Detection | anything in production |

Requirement text lives in this skill, verbatim from the standard:
- `references/requirements-c1-c6.md` — C1–C6
- `references/requirements-c7-c12.md` — C7–C12
- `references/ai-coding-tools.md` — Appendix C: secure use of AI coding assistants (applies to the development process itself, including sessions like this one)
- `references/workflow-integration.md` — how to weave requirements into design docs, PRs, releases, and regulated-context evidence

## Verification levels — pick once per system

- **L1**: baseline for any AI app touching untrusted input.
- **L2**: sensitive business/regulated data or adversarial context. **Default assumption for production systems.**
- **L3**: life-safety decisions, critical infrastructure, highly sensitive personal data. Medical devices making or informing clinical decisions belong here.

AISVS levels pair with ASVS levels — AISVS covers only the AI-specific layer and assumes general application security (authn, sessions, transport, secrets) is handled per ASVS at the same level. When reviewing, don't re-derive general appsec findings from AISVS; note them as ASVS-territory.

## The build-in workflow

**At design time (the highest-leverage moment):**
1. Identify which chapters apply using the table above — most LLM features hit C2, C7, C12 minimum; RAG adds C8; agents add C9; MCP adds C10.
2. Read the applicable sections from the references and pull the L1/L2 requirements into the design doc as acceptance criteria, cited by ID.
3. Flag requirements that shape architecture (instruction hierarchy, tool authorization, execution budgets, memory isolation) — these are cheap at design time and expensive later.

**At implementation/PR time:**
- For each PR touching AI surfaces, check the diff against the applicable sections; comment with specific IDs ("this input path needs v1.01-C2.1.4 — reject over-length input rather than truncating").
- Propose the concrete mitigation, not just the citation.

**At release time:**
- Walk the applicable chapters as a gate checklist at the chosen level; record pass/fail/N-A per requirement with a one-line justification. `references/workflow-integration.md` has the evidence format.

## Judgment notes

- Requirements begin "Verify that" — they're testable claims. Where possible, turn them into actual automated tests or CI checks rather than checklist rows.
- N/A is a legitimate answer but needs a reason ("no fine-tuning data → C1 N/A"), not silence.
- The standard is vendor-neutral: it says what to verify, never which product to buy.
- When the user's system is a regulated medical AI device, AISVS evidence dovetails with FDA cybersecurity documentation — see the mapping section in `references/workflow-integration.md`.
