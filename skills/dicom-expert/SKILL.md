---
name: dicom-expert
description: >-
  Expert guidance for working with DICOM — the medical imaging data and
  networking standard. Use this skill whenever the user works with medical
  images or imaging systems: reading/writing/creating DICOM files, MR/CT/
  mammography/ultrasound data, pixel data and transfer syntaxes, tags/VRs/
  sequences, UIDs, multi-frame or Enhanced objects, derived images
  (subtractions, MIPs, parametric maps), segmentations, structured reports
  (SR), presentation states, PACS integration, C-STORE/C-FIND/C-MOVE, DIMSE,
  DICOMweb (QIDO/WADO/STOW), Orthanc/dcm4chee, pydicom/pynetdicom/dcmtk,
  de-identification, or conformance statements. Trigger it even when the user
  doesn't say "DICOM" but is debugging why images won't load in a viewer or
  PACS, generating series from an algorithm's output, or parsing scanner data.
---

# DICOM Expert

DICOM (PS3.1–PS3.22, published continuously at dicom.nema.org — cite the current edition, not a year) governs both the *file format* and the *network protocols* of medical imaging. Most real-world pain comes from three places: metadata that violates the information model, pixel-data encoding mismatches, and interoperability gaps between what the standard allows and what PACS/viewers actually implement. This skill covers all three.

## How to use this skill

| Task | Reference file |
|---|---|
| Data model, tags/VRs/sequences, UIDs, pixel data, transfer syntaxes, multi-frame | `references/data-model.md` |
| MR objects, dynamic/temporal studies, derived images, SEG/SR/GSPS/parametric maps | `references/mr-and-derived-objects.md` |
| DIMSE services, associations, DICOMweb, worklists, storage commitment | `references/networking.md` |
| PACS integration realities, conformance, de-identification, validation | `references/interop-and-conformance.md` |
| pydicom/pynetdicom, dcmtk, Orthanc, test data, debugging recipes | `references/tooling.md` |

## Non-negotiable invariants (violating these breaks viewers/PACS silently)

1. **UID discipline.** Every SOP instance gets a globally unique SOPInstanceUID; series and study UIDs group correctly (same StudyInstanceUID across all series of one exam; new SeriesInstanceUID for every new series, including every derived series). Generate UIDs under your own registered root — never reuse, never hand-edit, never derive by string-editing another UID.
2. **The information model is a contract.** Patient → Study → Series → Instance. Attributes live at defined levels: patient/study attributes must be byte-identical across the study; series attributes identical across the series. Copying a source header and "just changing pixel data" without fixing instance-level attributes (SOPInstanceUID, InstanceNumber, ImagePositionPatient…) creates duplicates and mis-sorts.
3. **Derived data gets new identity but keeps patient/study/FrameOfReferenceUID** (when spatially aligned). Set ImageType to DERIVED\..., populate SourceImageSequence/DerivationDescription. Keep the same FrameOfReferenceUID if and only if geometry is truly preserved.
4. **Geometry attributes are load-bearing.** ImagePositionPatient, ImageOrientationPatient, PixelSpacing, SliceThickness/SpacingBetweenSlices drive MPR, registration, fusion, and measurements. Compute them; never copy from a source with different geometry.
5. **Pixel encoding must be internally consistent.** BitsAllocated/BitsStored/HighBit/PixelRepresentation/PhotometricInterpretation/SamplesPerPixel must match the actual pixel buffer and the transfer syntax. RescaleSlope/Intercept (or Real World Value Mapping) define meaning — losing them silently corrupts quantitative use.
6. **Character sets and VR limits are real.** SpecificCharacterSet must match encoded strings; respect VR length limits (LO=64, SH=16, PN component rules) — some archives truncate or reject violations.

## Working defaults

- **Python**: pydicom (files) + pynetdicom (network) + highdicom (SEG/SR/parametric maps — it enforces IOD correctness you'd otherwise hand-roll wrong).
- **CLI**: dcmtk (`dcmdump`, `storescu`, `findscu`, `movescu`, `echoscu`, `dcmodify`) for inspection and network debugging; `dciodvfy` (dicom3tools) for IOD validation.
- **Test PACS**: Orthanc — trivially scriptable (REST + Lua/Python plugins), perfect for CI integration tests.
- **Validate every object you create** with dciodvfy plus a real viewer (what validates can still hang a viewer; what a viewer tolerates can still fail an archive).
- New series conventions: sensible SeriesDescription (institutions filter/hang on it — keep it short, stable, and documented), sequential SeriesNumber that won't collide with scanner-generated series (convention: 1000+ offsets for derived series).

## Debugging heuristics

Images won't display → check transfer syntax support first (uncompress with `dcmdjpeg`/gdcm and retry), then photometric interpretation, then geometry. Won't store to PACS → `echoscu` first (association/AE config), then check presentation context rejection (SOP class or transfer syntax not accepted), then IOD validation. Series scrambled/mis-sorted → InstanceNumber vs. ImagePositionPatient ordering conflict, or duplicated UIDs. Query returns nothing → matching keys at wrong query level, or character-set mismatch. Measurements wrong → PixelSpacing vs. ImagerPixelSpacing confusion or missing rescale.
