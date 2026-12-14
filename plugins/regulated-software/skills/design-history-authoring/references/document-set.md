# Document Outlines & Drafting Guidance

Outlines for each deliverable. Sections marked *(Enhanced)* or *(Class C)* may be omitted below those thresholds. Every document gets the standard front matter block and a Revision History table (see authoring-conventions.md).

## Contents
- [Software Description](#software-description)
- [Software Development Plan](#software-development-plan)
- [Software Requirements Specification (SRS)](#software-requirements-specification-srs)
- [Architecture Document](#architecture-document)
- [Software Design Specification (SDS)](#software-design-specification-sds)
- [Risk Management File](#risk-management-file)
- [Verification & Validation documents](#verification--validation-documents)
- [SOUP List](#soup-list)
- [Cybersecurity documents](#cybersecurity-documents)
- [AI/ML documents](#aiml-documents)
- [Revision Level History & Unresolved Anomalies](#revision-level-history--unresolved-anomalies)

## Software Description

Purpose: orient the FDA reviewer in ~2–4 pages. Sections: device overview & intended use; software's role in achieving it; major features and operating principle; deployment environment (platforms, OS, cloud/on-prem, interfaces — PACS, EHR, protocols); user interaction summary; software safety class + documentation level with rationale. Write it last — it summarizes everything else.

## Software Development Plan

(62304 §5.1) Sections: scope & referenced procedures; lifecycle model (state it honestly — agile is fine, cite TIR45); deliverables per phase; standards/methods/tools (with versions); configuration management approach (branching, versioning scheme, release tagging); problem resolution process; integration strategy; V&V strategy overview; SOUP management; risk management integration points; documentation & review plan. Keep it a living document — plans that don't match practice are audit findings.

## Software Requirements Specification (SRS)

(62304 §5.2; FDA both levels)

```md
# SRS-001 Software Requirements Specification
1. Purpose & scope
2. Definitions, acronyms
3. References (system requirements, standards, risk file)
4. Requirement conventions   ← ID scheme, "shall" rules, attribute definitions
5. Functional requirements   ← grouped by feature area
6. Inputs/outputs & data definitions (formats, ranges, defaults)
7. Interface requirements (user, hardware, software/API, DICOM/HL7 where applicable)
8. Performance requirements (timing, throughput, accuracy targets)
9. Security requirements
10. Safety-related requirements / risk control requirements  ← each links risk IDs
11. Installation, platform & environment requirements
12. Regulatory/labeling-driven requirements
```

Requirement atom format:

```md
### SRS-014 {#srs-014}
**Requirement:** The system shall reject input series with slice thickness > 3.0 mm and log the rejection reason.
**Rationale:** Algorithm validated only ≤ 3.0 mm.
**Traces:** up: SYS-007 · risk: RSK-023 · verified-by: VER-031
```

One testable assertion per ID. Include tolerances and units. "Shall" = binding; "should" = goal (avoid); "may" = permission. Never renumber or reuse IDs; retire with status, don't delete.

## Architecture Document

(62304 §5.3; FDA "System & Software Architecture Design Chart") Sections: architectural overview + diagrams (context, container/component, data flow — use Mermaid so diagrams diff); software items and their safety-class decomposition with segregation rationale; interfaces between items and with external systems; SOUP items and their required functional/performance characteristics (§5.3.3–5.3.4); hardware/OS dependencies; redundancy/monitoring/fail-safe measures. FDA wants reviewers to *trace a clinical workflow through the boxes* — annotate diagrams with the primary use-case path.

## Software Design Specification (SDS)

*(Enhanced / Class C — 62304 §5.4)* Detailed design per software unit: purpose, algorithms (with references for published methods), data structures, error handling, resource usage. For algorithmic components (image processing pipelines etc.), specify each stage's inputs, parameters, and acceptance envelope. The SDS answers "could a competent engineer re-implement this and get equivalent behavior?"

## Risk Management File

(ISO 14971:2019) Three artifacts:

**Risk Management Plan** — scope, roles, risk acceptability criteria (the policy matrix: severity × probability), V&V of controls, production/postmarket data collection.

**Risk Analysis / Assessment** — hazard-driven at device level, plus software failure modes analysis. Table columns: `RSK-ID | Hazard | Foreseeable sequence | Hazardous situation | Harm | Sev | Prob(pre) | Risk(pre) | Controls (→ SRS IDs) | Prob(post) | Risk(post) | Verification (→ VER IDs)`. For software, probability of software failure is conventionally treated as 1 (assess P of the *sequence leading to harm*, per IEC/TR 80002-1) — don't argue software failure rates.

**Risk Management Report** — overall residual risk vs. acceptability criteria, benefit-risk determination, plan conformity.

Risk control hierarchy (in order): inherent safe design → protective measures (alarms, interlocks) → information for safety (labeling — weakest, use last).

## Verification & Validation documents

- **V&V Plan**: scope per level (unit *(Enhanced/Class B+)*, integration *(B+)*, system), environments, pass/fail criteria policy, regression strategy, roles, tools (with validation status of the tools themselves — test frameworks used to generate objective evidence need documented fitness).
- **Test Protocols**: per test — `VER-ID`, objective, traced requirements, preconditions/setup, numbered steps with expected results, data/fixtures. Written so a second person could execute identically.
- **Test Reports**: protocol ID + revision executed, software version tested (exact build hash), environment, results per step, deviations, anomalies raised, verdict, executor + date. **Reports document real executions — never draft results.** Structure yes; data no.
- Automated tests: the protocol can reference the test code (repo path + tag); the report includes the CI run artifact. Map test IDs to test function names 1:1.

## SOUP List

(62304 §8.1.2) Per item: name, version (exact), supplier, function used, requirements it fulfills, anomaly-list review evidence (release notes/CVEs reviewed, date), risk assessment of failure modes, update policy. Generate the inventory from lockfiles programmatically; the *assessment* columns are the human work. Keep in sync with the SBOM (cybersecurity) — one source, two views.

## Cybersecurity documents

(FDA cybersecurity guidance, Feb 2026) Threat model (STRIDE or equivalent, at system level in the deployed environment); security risk assessment (separate table from safety risks — different harm model: confidentiality/integrity/availability → patient harm paths); architecture security views (global, multi-patient harm, updatability, security use cases); SBOM (CycloneDX/SPDX, generated in CI); security testing summary; vulnerability management plan. Cross-link security risks that create safety risks into the 14971 file rather than duplicating.

## AI/ML documents

- **Model Description**: task, architecture, inputs (incl. acquisition constraints), outputs + how presented, operating points/thresholds and how chosen, calibration.
- **Data Management Document**: per dataset (train/tune/test) — source sites, collection dates, inclusion/exclusion, demographics & equipment distributions, annotation process (who, instructions, adjudication, QA), independence guarantees (patient- and site-level separation between train and test).
- **Performance Validation**: study design, reference standard, endpoints with acceptance criteria (pre-specified), results with CIs, subgroup performance, failure mode analysis.
- **PCCP** (if pursued): §1 Description of Modifications (bounded list, per-modification specifics); §2 Modification Protocol (data management, retraining, performance evaluation with acceptance criteria, update procedures per modification); §3 Impact Assessment (benefits/risks of each modification and of the PCCP as a whole).

## Revision Level History & Unresolved Anomalies

**Revision Level History**: table of releases — version, date, summary of changes, reason (feature/defect/security), affected documents. Generate the skeleton from git tags; the *reason* column is human.

**Unresolved Anomalies**: for the submitted version — anomaly ID, description, conditions, clinical/safety impact assessment, rationale for non-fix. Empty lists look implausible for real software; honest small lists with solid impact rationale read as maturity.
