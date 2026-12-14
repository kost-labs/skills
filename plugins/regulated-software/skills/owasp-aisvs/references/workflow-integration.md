# Integrating AISVS Into the Development Workflow

## Contents
- [Design-time integration](#design-time-integration)
- [PR review integration](#pr-review-integration)
- [Release gate](#release-gate)
- [Evidence record format](#evidence-record-format)
- [Turning requirements into automated checks](#turning-requirements-into-automated-checks)
- [Mapping to regulated-device documentation](#mapping-to-regulated-device-documentation)

## Design-time integration

When drafting a design doc or ADR for an AI feature, add an **AISVS Applicability** section:

```md
## AISVS Applicability (v1.01, target Level 2)

| Chapter | Applies | Why |
|---|---|---|
| C2 Input Validation | Yes | User text + uploaded images reach the model |
| C7 Output Control | Yes | Output rendered to clinicians |
| C8 Vector DB | No | No RAG in this feature |
| C9 Agentic | Yes | Tool-calling loop with 3 tools |

### Requirements adopted as acceptance criteria
- v1.01-C2.1.4 — reject over-length inputs (no truncation)
- v1.01-C9.1.x — execution budget + loop circuit breaker on the tool loop
- v1.01-C9.2.x — human approval for the report-finalization action
```

Architecture-shaping requirements to surface early (expensive to retrofit): instruction hierarchy enforcement (C2.1.6), output format enforcement (C7.1), memory/RAG access control aligned to source-document ACLs (C8.1), tool authorization and component isolation (C9.3), agent identity (C9.4), kill-switch/graceful degradation (C9.6), MCP authn/transport (C10.2–10.3).

## PR review integration

For each PR touching an AI surface, review the diff against the applicable chapter sections and comment with ID + concrete fix:

> `v1.01-C2.1.3`: this new endpoint feeds `request.notes` straight into the prompt. Route it through the injection screening used in `promptGuard.ts`.

Add a PR-template checkbox for AI-touching changes:

```md
- [ ] AISVS reviewed: chapters ___ checked at L__ ; new requirements affected: ___
```

Keep it honest by keeping it small — the reviewer checks the *sections* relevant to the diff, not the whole standard per PR.

## Release gate

Before a release that includes AI functionality, walk each applicable chapter at the target level and record a verdict per requirement: **pass** (with evidence pointer), **fail** (blocking or accepted-risk with sign-off), or **N/A** (with reason). First release does the full walk; subsequent releases re-verify only chapters touched since the last gate plus C12 (monitoring drifts silently).

## Evidence record format

One markdown file per release (or per system for continuous deploys), diff-friendly:

```md
---
system: acme-triage-agent
aisvs_version: "1.01"
target_level: 2
release: 2.3.0
date: 2026-08-12
reviewer: rh
---

## C2 Input Validation
| Req | Verdict | Evidence / reason |
|---|---|---|
| 2.1.1 | pass | normalizeInput() unit tests, `tests/input_norm.test.ts` |
| 2.1.4 | pass | maxTokens reject in gateway, `gateway/limits.ts:41` |
| 2.1.8 | n/a | L3 requirement; target is L2 |
```

Evidence pointers go to tests, code, config, or monitoring dashboards — things a future reader can re-verify, not adjectives.

## Turning requirements into automated checks

The best AISVS posture is requirements that can't regress:

- **Unit/integration tests**: input rejection behavior (C2.1.4, C2.1.5), output schema enforcement (C7.1), memory expiry (C8.3), execution budgets and loop limits (C9.1).
- **CI checks**: model artifact hash/signature verification (C6.1), AI-BOM generation and diff (C6.2), pinned model versions (C3.1).
- **Red-team test suites**: keep a versioned prompt-injection/jailbreak corpus and run it as a regression suite (C2.1, C11.1); add every incident's payload to the corpus.
- **Runtime**: structured logging of prompts/responses with privacy controls (C12.1), drift monitors (C12.3), anomaly alerts (C12.2) — verify alerts fire with a synthetic canary, not by assumption.

## Mapping to regulated-device documentation

For AI features inside a regulated medical device (FDA context), AISVS work products feed submission and QMS documentation rather than duplicating it:

| AISVS artifact | Feeds into |
|---|---|
| Applicability + level rationale | Cybersecurity risk management plan/report (FDA premarket cybersecurity guidance, final Feb 3, 2026) |
| C6 AI-BOM | SBOM required in premarket cybersecurity documentation |
| Release-gate evidence records | Design verification records; cybersecurity testing evidence |
| C2/C7/C11 red-team results | Threat modeling + penetration/robustness testing sections |
| C3 lifecycle controls | Software configuration management + change control (IEC 62304 §5.7–5.8, §8); PCCP change protocols for AI models |
| C12 monitoring plan | Postmarket cybersecurity management; real-world performance monitoring plans for AI-enabled devices |

AISVS does NOT cover AI governance/ethics documentation (model cards, impact assessments) — that's ISO/IEC 42001 / NIST AI RMF territory — nor general appsec (ASVS). Say so explicitly in submission docs to preempt "why isn't X here" questions.
