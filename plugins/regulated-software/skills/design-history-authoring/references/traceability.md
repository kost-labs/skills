# Traceability

## Contents
- [The trace model](#the-trace-model)
- [Front matter + inline trace encoding](#front-matter--inline-trace-encoding)
- [Generating matrices](#generating-matrices)
- [Mermaid trace views](#mermaid-trace-views)
- [Trace integrity rules](#trace-integrity-rules)

## The trace model

The chain regulators walk (62304 §5.1.1c, ISO 14971, FDA V&V expectations):

```
User Needs / Intended Use (UN-)
   ↓ satisfies
System Requirements (SYS-)
   ↓ derives
Software Requirements (SRS-)          ←→ mitigates: Risks (RSK-)
   ↓ implements
Design Elements (SDS- / ARCH-)
   ↓ verified-by
Verification Protocols (VER-) → Reports (RPT-)
   plus: Validation (VAL-) closing the loop back to UN-
```

Two orthogonal chains matter and are audited separately: **requirements→test** (nothing unverified, nothing untested) and **risk→control→verification** (every control implemented and proven). Anomalies (ANO-) attach to the requirements they violate.

## Front matter + inline trace encoding

Encode trace edges in structured front matter (whole-document scope) and inline requirement blocks (atom scope):

```yaml
---
document_id: VER-031
type: verification-protocol
verifies: [SRS-014, SRS-015]
---
```

```md
### SRS-014 {#srs-014}
**Requirement:** …
**Traces:** up: SYS-007 · risk: RSK-023 · verified-by: VER-031
```

Rules that make this machine-readable: one canonical ID pattern per artifact type (`^(UN|SYS|SRS|SDS|ARCH|RSK|VER|RPT|VAL|ANO)-\d{3,}$`); IDs appear as headings with explicit anchors; trace lines always labeled with the edge type (`up:`, `risk:`, `verified-by:`, `implements:`). Pick direction conventions once: children point up (SRS→SYS), verification points at what it verifies.

## Generating matrices

Never hand-maintain a matrix — parse the docs and emit it. Approach (a ~100-line script; regenerate in CI):

1. Walk the docs tree; extract front matter (yaml) + inline `**Traces:**` lines per requirement atom.
2. Build the edge list; validate IDs against the pattern; resolve every referenced ID to a defined ID.
3. Emit: forward matrix (UN→SYS→SRS→VER→result), risk control matrix (RSK→controlling SRS→VER→result), and an **orphans report** — requirements with no verification, risks with no control, controls with no verification, references to nonexistent IDs.
4. Fail CI on orphans (allow an explicit waiver list with reasons).

Matrix output as markdown tables into a generated docs page (mark it generated; humans edit sources, not the matrix).

## Mermaid trace views

For design reviews, per-feature trace subgraphs communicate far better than the full matrix:

```mermaid
flowchart TD
  UN2[UN-002 Detect lesions ≥5mm] --> SYS7[SYS-007 Series QC]
  SYS7 --> SRS14[SRS-014 Reject >3mm slices]
  RSK23[RSK-023 Missed lesion on thick slices] -.mitigated by.-> SRS14
  SRS14 --> VER31[VER-031 Slice-thickness rejection test]
  VER31 --> RPT31[RPT-031 ✅ v1.2.0]
```

Generate these from the same edge list, filtered to one user need or one risk.

## Trace integrity rules

- Every SRS traces up to a SYS or UN (or is explicitly tagged `derived` with rationale — 62304 allows derived requirements but they must be flagged).
- Every risk control in the risk table names SRS IDs that exist; every SRS tagged as risk control names RSK IDs that exist.
- Every SRS has ≥1 verification; every verification's report cites the exact software version.
- ID immutability: retire (status: withdrawn + reason) instead of deleting; never reuse.
- When a requirement changes materially, its verification status resets — track `verified_against_revision` so stale verifications are detectable.
- Run the orphan check before every design review and release; the empty orphans report is the definition of "traceability complete".
