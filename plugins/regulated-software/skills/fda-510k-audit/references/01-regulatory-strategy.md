# Regulatory Strategy

**Purpose:** Guides selection of the appropriate 510(k) submission type, construction of substantial-equivalence arguments, predicate identification, and preparation of a complete eSTAR submission package that passes FDA technical screening (and, for the rare non-eSTAR submission, the Refuse to Accept review).

> Written against FDA guidance current as of 2026-12. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [510(k) Submission Types](#1-510k-submission-types)
2. [Substantial Equivalence Framework](#2-substantial-equivalence-framework)
3. [Predicate Device Selection](#3-predicate-device-selection)
4. [Intended Use and Indications for Use](#4-intended-use-and-indications-for-use)
5. [eSTAR, Technical Screening, and Acceptance](#5-estar-technical-screening-and-acceptance)
6. [Required artifacts](#6-required-artifacts)

---

## 1. 510(k) Submission Types

FDA offers three 510(k) submission types. The correct type is determined by the nature of the device, the relationship to any prior cleared device, and the evidence available to support substantial equivalence.

### Traditional 510(k)

The **default pathway** for new devices and for companies submitting their first clearance in a device category. Demonstrates substantial equivalence through descriptive device information, performance testing data, and an SE comparison addressing both intended use and technological characteristics (21 CFR 807.87).

Most device software submissions use the Traditional 510(k) when no special condition exists.

### Special 510(k)

Available **only when a submitter modifies its own legally marketed device**—the same legal entity that obtained the original clearance. Requirements:

- The modification must not change the device's **intended use**.
- The modification must not alter the device's **fundamental scientific technology**.
- Evidence of equivalence relies principally on **design controls** (QMSR: 21 CFR 820.10(c) / ISO 13485:2016 Clause 7.3; formerly 21 CFR 820.30) rather than full performance data, though new safety/effectiveness questions may trigger additional testing.

Guidance: "The Special 510(k) Program," FDA, September 13, 2019 (media/116418).

### Abbreviated 510(k)

Relies on one or more of: FDA guidance documents, special controls, or FDA-recognized consensus standards. The submitter provides a **Declaration of Conformity** (DoC) to the relevant standard or guidance in lieu of some or all performance testing.

- Appropriate when a recognized standard fully characterizes the performance of the device.
- Partial DoC acceptable when a standard covers a subset of performance; remaining elements are addressed conventionally.

Guidance: "The Abbreviated 510(k) Program," FDA, September 13, 2019 (media/72646).

### Submission Type Decision Matrix

| Condition | Type |
|-----------|------|
| New device, or submitter does not hold the predicate clearance | Traditional |
| Submitter's own device; modification does not change intended use or fundamental scientific technology | Special |
| Recognized standard fully characterizes the device; submitter can declare conformity | Abbreviated |
| Recognized standard covers part of performance; remaining elements addressed conventionally | Abbreviated (partial DoC) or Traditional |

> Reference: 21 CFR Part 807 Subpart E; FDA 510(k) Submission Programs page at `fda.gov/medical-devices/premarket-notification-510k/510k-submission-programs`.

---

## 2. Substantial Equivalence Framework

### Statutory Test

Substantial equivalence (SE) is the central legal determination in a 510(k) review. Under 21 USC 360c(i)(1), a device is substantially equivalent to a predicate if it has:

1. **The same intended use** as the predicate; **and**
2. **The same technological characteristics** as the predicate; **or**
   - Different technological characteristics, but data shows the device is at least as safe and effective as the predicate, and the different characteristics do not raise new questions of safety or effectiveness.

A finding of **not substantially equivalent (NSE)** results when:
- The intended use differs from the predicate, **or**
- The technological characteristics differ and raise new questions of safety or effectiveness that cannot be resolved by the submitted data.

### SE Flowchart (summary)

```
Valid predicate legally marketed?
  ↓ Yes
Same intended use?
  ↓ Yes
Same technological characteristics?
  ├─ Yes → SE (if valid predicate)
  └─ No → Do different tech characteristics raise new S&E questions?
           ├─ No (with acceptable data) → SE
           └─ Yes or insufficient data → NSE
```

Guidance: "The 510(k) Program: Evaluating Substantial Equivalence in Premarket Notifications," FDA, July 28, 2014 (media/82395).

### Constructing the SE Comparison

The SE comparison document must address each dimension of the predicate's performance that is relevant to its intended use:

- Side-by-side table of intended use (predicate vs subject device)
- Side-by-side table of technological characteristics (materials, design, energy source, operating principles, software algorithms)
- For each difference: explain why the difference does not raise new questions of safety or effectiveness, or provide performance data demonstrating equivalence

---

## 3. Predicate Device Selection

### Eligible Predicates

A valid predicate is a legally marketed device that is:

- Cleared by FDA under 510(k), **or**
- Exempt from 510(k) and legally marketed in that exempt status, **or**
- Legally marketed before May 28, 1976 (pre-amendments device), **or**
- Reclassified from Class III and brought to market under a PMA that was then down-classified

A device is **not** an eligible predicate if it has been:
- Found not substantially equivalent (NSE) in a prior 510(k) review
- Recalled due to a safety or effectiveness problem that has not been corrected
- Removed from the market for safety or effectiveness reasons

### Predicate Search

Use the **FDA 510(k) database** (`accessdata.fda.gov/scripts/cdrh/cfdocs/cfPMN/pmn.cfm`) to identify cleared devices by product code, regulation number, device name, or submitter.

Guidance: "Best Practices for Selecting a Predicate Device," FDA (media/171838).
Additional guidance: `fda.gov/medical-devices/premarket-notification-510k/how-find-and-effectively-use-predicate-devices`.

### Split Predicates

When no single predicate satisfies both intended use and technological characteristics, a submitter may cite **two predicates**: one for intended use and one for technological characteristics. Both predicates must be valid; the approach must be explicitly stated and justified.

---

## 4. Intended Use and Indications for Use

### Definitions

**Intended use** is the general purpose or function of the device, determined by the objective intent of the person legally responsible for the labeling (21 CFR 801.4). A change in intended use compared to the predicate generally leads to NSE.

**Indications for use** are the specific disease, condition, purpose, or patient population documented on FDA Form 3881. A change in indications for use creates a **new intended use only if the change affects the safety or effectiveness** of the device relative to the predicate.

### Indications That Do Not Typically Create a New Intended Use

- Narrowing the patient population (e.g., restricting to adults when the predicate covers all ages) generally does not create a new intended use if no new safety or effectiveness questions arise.

### Indications That Typically Do Create a New Intended Use

- Expanding to a new anatomic region, disease class, or clinical decision domain
- Adding a diagnostic, therapeutic, or monitoring function not within the predicate's labeled scope

---

## 5. eSTAR, Technical Screening, and Acceptance

### eSTAR is mandatory

- **510(k):** electronic submission using eSTAR has been required since **October 1, 2023** (FR notice 2022-20512, September 22, 2022, for the guidance "Electronic Submission Template for Medical Device 510(k) Submissions").
- **De Novo:** required since **October 1, 2025** (guidance "Electronic Submission Template for Medical Device De Novo Requests," August 2024).
- FDA's eSTAR page states eSTAR is mandatory for "all medical device premarket notification (510(k)) and De Novo submissions, unless exempted."
- **Current version:** nIVD eSTAR and IVD eSTAR **7.1** were listed on FDA's eSTAR page as of 2026-12. Versions change; **check the eSTAR page** (`fda.gov/medical-devices/how-study-and-market-your-device/estar-program`) for the current version before building the package, and do not reuse an older template.
- **Submission route:** CDRH 510(k) and De Novo eSTARs must be submitted through the **CDRH Portal**.

### Technical screening (eSTAR) instead of RTA

eSTAR submissions are not expected to go through a Refuse to Accept (RTA) review. FDA runs virus scanning and **technical screening** instead. If an eSTAR fails technical screening, FDA may place it on a **technical screening hold for up to 180 days** (per FDA's eSTAR page); check that page for what the submitter must send during the hold and what happens if the hold runs out. The eSTAR template's built-in completeness checks catch most missing-element problems before submission, so an audit should confirm the template is the current version and every required section is filled, not merely attached.

### Refuse to Accept (non-eSTAR context only)

For a submission that is exempt from eSTAR, FDA's acceptance review under "Refuse to Accept Policy for 510(k)s," FDA, April 21, 2022 (media/83888) still applies: a 15-calendar-day acceptance review, with an RTA Hold (and no review clock) if required elements are missing. The RTA acceptance checklists (`fda.gov/medical-devices/premarket-notification-510k/acceptance-checklists-510ks`) remain a useful completeness reference even for eSTAR packages, because they list the elements FDA expects. RTA enforcement for cybersecurity information in cyber-device submissions began October 1, 2023.

---

## 6. Required artifacts

> Each item in this checklist corresponds to an element the audit will verify is present, complete, and correctly cited. Items carry the primary regulatory citation.

- [ ] **510(k) type selected and justified** — Traditional, Special, or Abbreviated; rationale documented and meets the applicable eligibility criteria. _Cite: 21 CFR Part 807 Subpart E; "The Special 510(k) Program," Sept 13, 2019; "The Abbreviated 510(k) Program," Sept 13, 2019._
- [ ] **Intended use statement** — objective, non-promotional, one or two sentences; consistent with cleared labeling and 21 CFR 801.4. _Cite: 21 CFR 801.4; 21 USC 360c(i)(1)._
- [ ] **Indications for use statement** — drafted at clinical specificity required by FDA Form 3881; completed Form 3881 included in submission. _Cite: 21 CFR 807.87(e)._
- [ ] **Predicate(s) identified and legally marketed** — each predicate confirmed as legally marketed via FDA 510(k) database; no NSE, recalled, or otherwise invalid predicate cited. _Cite: 21 USC 360c(i)(1); SE guidance July 28, 2014 (media/82395)._
- [ ] **Substantial-equivalence comparison — intended use** — side-by-side table comparing subject device and predicate intended use; any difference analyzed for new safety/effectiveness questions. _Cite: 21 USC 360c(i)(1); 21 CFR 807.87(f); SE guidance July 28, 2014._
- [ ] **Substantial-equivalence comparison — technological characteristics** — side-by-side comparison of technological characteristics; for each difference, data or rationale showing no new questions of safety or effectiveness. _Cite: 21 USC 360c(i)(1); SE guidance July 28, 2014._
- [ ] **Product code and regulation identified** — three-letter product code confirmed in FDA Product Classification Database; applicable regulation number (21 CFR part/section) documented; device class (I/II/III) confirmed. _Cite: 21 CFR Chapter I, Subchapter H._
- [ ] **Cover sheet information (Form FDA 3514 content)** — completed in the eSTAR (or as a separate form for a non-eSTAR submission). _Cite: eSTAR 510(k) guidance (FR 2022-20512); RTA guidance, April 21, 2022 (media/83888), for non-eSTAR context._
- [ ] **Cover letter** — included; addresses submission type, device name, intended use summary, and predicate(s). _Cite: eSTAR template; RTA guidance, April 21, 2022 (non-eSTAR context)._
- [ ] **510(k) Summary (21 CFR 807.92) or 510(k) Statement (21 CFR 807.93)** — one or the other included; if Summary, contains all required elements (807.92(a)(1)–(7)); if Statement, signed certification included. _Cite: 21 CFR 807.92; 21 CFR 807.93._
- [ ] **Truthful and Accurate statement** — signed statement included per 21 CFR 807.87(k). _Cite: 21 CFR 807.87(k)._
- [ ] **MDUFA user fee paid** — fee payment documentation or exemption/waiver documentation included. _Cite: 21 USC 379j; verify the current MDUFA fee and payment policy at fda.gov._
- [ ] **Submission via eSTAR through the CDRH Portal** — package built in the current eSTAR version (7.1 as of 2026-12; check the eSTAR page for the current version) and submitted through the CDRH Portal; all required eSTAR sections completed so the package passes technical screening (hold of up to 180 days if it fails). _Cite: "Electronic Submission Template for Medical Device 510(k) Submissions" (eSTAR required since Oct 1, 2023); FDA eSTAR program page._

---

*End of `01-regulatory-strategy.md`*
