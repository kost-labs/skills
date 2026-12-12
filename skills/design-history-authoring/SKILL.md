---
name: design-history-authoring
description: >-
  Author medical-device software design documentation — IEC 62304 lifecycle
  documents, ISO 14971 risk management files, and FDA premarket (510(k)/De
  Novo/PMA) software documentation — as structured, traceable, Docusaurus-ready
  markdown. Use this skill whenever the user wants to write, draft, outline, or
  restructure any regulated device documentation: software requirements
  specifications (SRS), software design specifications (SDS), architecture
  documents, risk analyses/FMEAs, hazard analyses, verification & validation
  plans/protocols/reports, traceability matrices, SOUP lists, cybersecurity
  documentation, revision histories, unresolved anomaly reports, or AI/ML
  device documentation (model descriptions, data management, PCCPs). Also use
  it when the user mentions DHF, design history file, design controls, IEC
  62304, ISO 14971, 510(k) documentation, eSTAR, or "submission-ready" docs —
  even if they only ask for "a requirements doc" for a medical device project.
---

# Design History Authoring

This skill writes the documentation a medical-device software team must produce — shaped so the same source files serve three masters at once: the engineering team (readable docs-as-code), the QMS (controlled documents with IDs, revisions, approvals), and the FDA submission (extractable into eSTAR attachments). It is a drafting accelerator: everything produced needs review by the people who own the design and, where judgments touch regulatory strategy, a qualified RA/QA professional.

## How to use this skill

| Task | Reference file |
|---|---|
| Which documents are required, per IEC 62304 class and FDA documentation level; current guidance landscape | `references/regulatory-landscape.md` |
| Outlines + drafting guidance for every deliverable (SRS, SDS, architecture, risk file, V&V, SOUP, cybersecurity, AI/ML docs) | `references/document-set.md` |
| Trace model, front matter schema, generating traceability matrices | `references/traceability.md` |
| File conventions, document control front matter, Docusaurus integration, review/approval lifecycle | `references/authoring-conventions.md` |

## Before drafting anything, establish four facts

1. **IEC 62304 software safety class** (A / B / C) — determines which lifecycle documents and detail depth are required. C (death/serious injury possible) requires the full set including detailed design.
2. **FDA documentation level** (Basic / Enhanced, per the 2023 premarket software guidance) — Enhanced applies when failure could present a hazardous situation with serious-harm potential (most diagnostic/therapeutic AI qualifies). Enhanced adds the Software Design Specification and full development-practices description.
3. **Is there an AI/ML model?** If yes, the doc set grows: model description, data management documentation, performance validation, transparency materials, and optionally a PCCP.
4. **Existing conventions** — if the project already has document IDs, templates, or a numbering scheme, match them exactly. Consistency beats elegance in controlled documents.

State these four determinations at the top of your work (with rationale) — they're themselves a required record (Documentation Level Evaluation).

## Core drafting principles

- **Every statement in a spec must be verifiable or traceable.** Requirements use "shall" + one testable assertion each + a unique ID that never gets reused. No "and" chains hiding three requirements in one ID; no "user-friendly" untestables.
- **Write the trace as you write the doc.** Each requirement carries `traces_to` links (up to user needs / system requirements, down to design elements, out to risk controls). The matrix is *generated* from these, never hand-maintained. See `references/traceability.md`.
- **Risk file and requirements co-evolve.** A risk control that isn't a requirement isn't real; a requirement marked as a risk control must link the risk ID it mitigates (ISO 14971 traceability + IEC 62304 §5.1.1/7.2.2).
- **One document, one purpose.** Don't blend SRS and SDS content; reviewers (internal and FDA) look for specific documents answering specific questions.
- **Documents are dated evidence.** Include revision history tables, document IDs, and status in front matter from the first draft — retrofitting document control is painful and looks bad in audit.
- **Plain declarative prose.** No marketing language, no aspirational claims, no "robust"/"state-of-the-art". An auditor reads every adjective as a claim to verify.

## Output conventions (summary — full detail in authoring-conventions.md)

Emit documents as markdown with document-control front matter:

```yaml
---
document_id: SRS-001
title: Software Requirements Specification — <System>
revision: "0.3"
status: draft            # draft | in-review | approved | superseded
effective_date: null
author: <name>
approvers: []
standards: [IEC 62304:2006+A1:2015 §5.2, "FDA SW Guidance (2023)"]
---
```

When the project uses Docusaurus (check for `docusaurus.config.*`), follow the docusaurus-expert skill's conventions and place documents in the docs tree with sidebar metadata; align `docs:version` snapshots with release tags so each doc set is traceable to a software version.

## What this skill does not do

It doesn't decide regulatory strategy (classification, predicate selection, submission pathway), doesn't replace design reviews, and doesn't generate evidence — test reports document real test executions; this skill drafts the protocols and report *structure*, humans supply results. When asked to fabricate plausible-looking results or backdate records, decline and say why: falsified design history is both an audit failure and a legal problem.
