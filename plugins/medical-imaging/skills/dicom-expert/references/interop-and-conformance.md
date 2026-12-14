# Interoperability, Conformance & De-identification

## Contents
- [PACS integration realities](#pacs-integration-realities)
- [Series & instance conventions that make PACS behave](#series--instance-conventions-that-make-pacs-behave)
- [Conformance statements](#conformance-statements)
- [IHE profiles](#ihe-profiles)
- [De-identification](#de-identification)
- [Validation before shipping](#validation-before-shipping)

## PACS integration realities

The standard defines what's legal; sites define what works. Expect and design for:

- **Attribute coercion**: archives rewrite PatientID/names/accession against their master record on ingest (that 0xB000 warning). Don't key on values you sent — re-query for what the PACS stored.
- **Enhanced multi-frame gaps**: plenty of deployed viewers mishandle Enhanced MR/SEG/Parametric Maps. Inventory the site's viewers before choosing output IODs; keep a classic-object fallback path.
- **Hanging protocols key on SeriesDescription/SeriesNumber/ImageType** — your derived-series naming is a UI contract with radiologists. Publish the convention, keep it stable across versions, and make it configurable per site.
- **Auto-routing**: sites route on AE title, modality, ImageType, or description — another reason derived output must be consistently labeled.
- **Order matters less than completeness**: viewers assemble series as instances arrive, but workflows trigger on "study complete" heuristics; send derived series promptly and use storage commitment where offered.
- **Private tag survival is not guaranteed**: archives may strip unknown private groups. Anything you *need* downstream goes in standard attributes or your own database, keyed by SOPInstanceUID.

## Series & instance conventions that make PACS behave

- SeriesNumber: unique within study, stable meaning across product versions; reserve a numeric block for your outputs (source+1000 style or fixed 8xx/9xx ranges) and document it.
- SeriesDescription: ≤64 chars (LO), no PHI, deterministic template (`<PRODUCT> SUB dyn2-pre`), version-independent (put versions in SoftwareVersions (0018,1020), not descriptions).
- InstanceNumber: monotonically ordered along the primary sort axis you intend.
- ContentDate/Time: when the derived object was created; AcquisitionDate/Time: inherit source acquisition semantics or omit — don't fake acquisition times on derived data.
- StationName / Manufacturer / ManufacturerModelName / SoftwareVersions / DeviceSerialNumber: fill honestly — this is how sites (and you, in support tickets) identify your output in the wild.

## Conformance statements

Every product that speaks DICOM ships a Conformance Statement (PS3.2 defines the template). Structure: implementation model (AEs and data flows diagram); per-AE: SOP classes supported as SCU/SCP, transfer syntaxes accepted/proposed, association policies (max PDU, contexts); communication profiles (TLS); extensions/specializations/privatizations (your private blocks, documented element by element); configuration (AE titles, ports, coercion behavior); media support if any. Write it from the code (ideally generate the SOP-class/syntax tables from the same config the code uses) — a conformance statement that drifts from implementation is worse than none. Reviewers of your 510(k) and every site's PACS admin will read it.

## IHE profiles

IHE profiles bundle DICOM/HL7 into deployable workflows; sites speak IHE vocabulary. Relevant ones: SWF (Scheduled Workflow — modality/PACS basics), PIR (patient info reconciliation), KIN (key image notes), CPI (consistent presentation), AIR/AIW-I (AI results / AI workflow for imaging — the emerging home for algorithm-output integration, built on SR/SEG/UPS), XDS-I (cross-enterprise sharing). Claiming an IHE profile (with Connectathon results) communicates integration capability faster than any SOP-class list.

## De-identification

PS3.15 Annex E defines the real spec: the **Basic Application Level Confidentiality Profile** plus options (Retain Longitudinal Temporal Information with Modified Dates, Retain Patient Characteristics, Retain Device Identity, Clean Pixel Data, Clean Descriptors…). Practice:

- Use the Annex E action tables (per-attribute: remove/replace/keep/clean), not an ad-hoc tag list. Libraries: pydicom + `deid` (PyDicom project), gdcm anonymizer, DicomCleaner (PixelMed).
- **UIDs must be remapped consistently** (same original UID → same replacement across the whole dataset) or you destroy study/series structure and cross-references (SourceImageSequence, SR references).
- Dates: prefer consistent offset per patient (retain-longitudinal option) over blanking — temporal structure is often scientifically necessary.
- **Burned-in PHI**: ultrasound, secondary capture, and screenshots carry pixels with names/MRNs. Check BurnedInAnnotation but never trust it — OCR/manual review for modalities at risk; Clean Pixel Data option with masking.
- Private tags: default remove; retain only those you've individually assessed (vendor private blocks can carry names, dates, operator IDs).
- Record the de-identification method (DeidentificationMethod / DeidentificationMethodCodeSequence, PatientIdentityRemoved = YES).
- De-identification for research/ML datasets is also a *documentation* task — the method statement belongs in your data management file.

## Validation before shipping

Layered checklist for any object your code emits:

1. `dciodvfy` (dicom3tools) — IOD/module/type validation; fix every error, understand every warning.
2. pydicom round-trip + `python -m pydicom.util.codify` sanity reading.
3. Render in ≥2 independent viewers (e.g. OHIF, Horos/OsiriX, MicroDicom, target PACS viewer) — check orientation labels, laterality, windowing, measurements against ground truth.
4. Store to a test archive (Orthanc) and re-retrieve — verifies meta consistency and survives-a-roundtrip.
5. Cross-vendor spot check on real scanner data from every vendor/model you claim to support — vendors differ in exactly the attributes you assumed were universal.
6. Automate 1, 2, and 4 in CI with golden datasets; treat new-vendor onboarding as adding fixtures.
