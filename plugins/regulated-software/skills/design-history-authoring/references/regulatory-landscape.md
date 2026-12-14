# Regulatory Landscape for Device Software Documentation

Accurate as of mid-2026. Guidance evolves — when a determination hinges on a guidance detail, verify against fda.gov before relying on it.

## Contents
- [The framework stack](#the-framework-stack)
- [IEC 62304 safety classes and required deliverables](#iec-62304-safety-classes-and-required-deliverables)
- [FDA documentation levels (2023 guidance)](#fda-documentation-levels-2023-guidance)
- [FDA submission document set](#fda-submission-document-set)
- [Cybersecurity documentation (Feb 2026 guidance)](#cybersecurity-documentation-feb-2026-guidance)
- [AI/ML-specific documentation](#aiml-specific-documentation)
- [QMSR and terminology](#qmsr-and-terminology)

## The framework stack

| Layer | Instrument | Governs |
|---|---|---|
| US regulation | 21 CFR 820 (QMSR — ISO 13485:2016 incorporated by reference, effective Feb 2, 2026) | Quality system incl. design controls |
| Process standard | IEC 62304:2006+A1:2015 | Software lifecycle processes & deliverables |
| Risk standard | ISO 14971:2019 (+ ISO/TR 24971 guidance) | Risk management process & file |
| Usability | IEC 62366-1 | Use-related risk, HFE documentation |
| FDA guidance | Content of Premarket Submissions for Device Software Functions (final, June 2023) | What software docs go in a submission |
| FDA guidance | Cybersecurity in Medical Devices: Quality Management System Considerations and Content of Premarket Submissions (final, Feb 3, 2026; supersedes the June 27, 2025 version) | Security documentation |
| FDA guidance | PCCP for AI-Enabled Device Software Functions (final; current version Aug 18, 2025, originally Dec 4, 2024 — FDA doesn't list what changed) | Pre-authorized AI model changes |
| FDA guidance | AI-Enabled Device Software Functions: Lifecycle Management & Marketing Submission Recommendations (draft, Jan 2025 — check current status) | AI/ML documentation across TPLC |
| Agile bridge | AAMI TIR45 | Mapping agile practice onto 62304 |

FDA recognizes IEC 62304 as a consensus standard: documenting to 62304 largely satisfies the software portions of a submission, and a Declaration of Conformity can substitute for some narrative.

## IEC 62304 safety classes and required deliverables

Class assignment (per §4.3): **A** — no injury possible; **B** — non-serious injury possible; **C** — death or serious injury possible. Class is assigned per software system and can be decomposed per item (a Class C system may contain segregated Class A items if segregation is justified and documented).

| Deliverable (62304 ref) | A | B | C |
|---|---|---|---|
| Software development plan (§5.1) | ✓ | ✓ | ✓ |
| Software requirements analysis (§5.2) | ✓ | ✓ | ✓ |
| Software architecture (§5.3) | | ✓ | ✓ |
| Software detailed design (§5.4) | | | ✓ |
| Unit implementation & verification (§5.5) | ✓* | ✓ | ✓ |
| Integration & integration testing (§5.6) | | ✓ | ✓ |
| Software system testing (§5.7) | ✓ | ✓ | ✓ |
| Release documentation (§5.8) | ✓ | ✓ | ✓ |
| Maintenance plan/process (§6) | ✓ | ✓ | ✓ |
| Risk management incl. SOUP risk (§7) | ✓† | ✓ | ✓ |
| Configuration management (§8) | ✓ | ✓ | ✓ |
| Problem resolution (§9) | ✓ | ✓ | ✓ |

\* implementation only; † 14971 always applies at device level. When in doubt on class, document the rationale — the classification decision itself is a required record.

## FDA documentation levels (2023 guidance)

Two levels replace the old minor/moderate/major concern tiers:

- **Basic** — default.
- **Enhanced** — required when the device is combination-product constituent, intended for testing blood/tissue for transfusion/transplantation compatibility, Class III, or a software failure could present a hazardous situation with probable serious injury/death (directly or through delayed/wrong care). Most diagnostic AI (e.g., CAD) lands Enhanced — assess honestly.

A **Documentation Level Evaluation** stating the level and rationale is itself a submission document.

## FDA submission document set

Per the 2023 guidance (eSTAR structures these as discrete attachments):

| Document | Basic | Enhanced |
|---|---|---|
| Documentation Level Evaluation | ✓ | ✓ |
| Software Description | ✓ | ✓ |
| Risk Management File (plan, assessment, report) | ✓ | ✓ |
| Software Requirements Specification (SRS) | ✓ | ✓ |
| System & Software Architecture Design Chart | ✓ | ✓ |
| Software Design Specification (SDS) | | ✓ |
| Software Development & Maintenance Practices | Declaration of Conformity (e.g. to 62304) or summary | Full description or DoC + supplement |
| Software Testing (V&V) | System-level summary + protocols/results | + unit & integration level detail |
| Revision Level History | ✓ | ✓ |
| Unresolved Anomalies list with risk assessment | ✓ | ✓ |

## Cybersecurity documentation (Feb 2026 guidance)

Required for any device with software + connectivity (a "cyber device" under FD&C §524B):

- Security risk management plan & report (distinct from safety risk management — different harm model; cross-reference, don't merge)
- Threat model (system-level, covering the deployed environment)
- Security architecture views: global system, multi-patient harm, updatability/patchability, security use case views
- **SBOM** (machine-readable, e.g. CycloneDX/SPDX, + support-status metadata)
- Security testing documentation (incl. vulnerability testing, penetration testing)
- Vulnerability management & postmarket plan (coordinated disclosure, patching)
- Labeling: security-relevant user documentation

## AI/ML-specific documentation

For AI-enabled device software functions, expect to add (per the Jan 2025 draft guidance and current review practice):

- **Model description**: architecture, inputs/outputs, intended interaction with clinical workflow
- **Data management**: training/tuning/test dataset provenance, inclusion/exclusion, demographics, labeling/annotation process and QA, train/test independence (site-level separation matters)
- **Performance validation**: standalone performance, subgroup analyses, comparison to predicate/reference standard
- **Usability/transparency**: how outputs are presented, user-facing model facts (model cards)
- **PCCP** (optional but valuable): description of planned modifications + modification protocol (data, retraining, validation acceptance criteria per change type) + impact assessment. A cleared PCCP lets you ship pre-specified model updates without new 510(k)s — decide early because the validation machinery must exist to reference.

## QMSR and terminology

Since Feb 2, 2026, 21 CFR 820 incorporates ISO 13485:2016 (the QMSR). The familiar term **DHF (Design History File)** from old §820.30(j) maps to ISO 13485 §7.3.10 **design and development file**. Keep using "DHF" informally if the team does, but new controlled documents should cite ISO 13485 clauses. Practical effect on authoring: design-control records (plans, inputs, outputs, reviews, verification, validation, transfer, changes) are all still required — organized per 13485's clause structure.
