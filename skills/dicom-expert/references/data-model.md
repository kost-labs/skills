# DICOM Data Model

## Contents
- [Information model](#information-model)
- [Data elements, tags, VRs](#data-elements-tags-vrs)
- [Sequences](#sequences)
- [UIDs](#uids)
- [File format & meta information](#file-format--meta-information)
- [Transfer syntaxes](#transfer-syntaxes)
- [Pixel data](#pixel-data)
- [Classic vs Enhanced multi-frame](#classic-vs-enhanced-multi-frame)
- [Character sets](#character-sets)

## Information model

```
Patient (PatientID, PatientName, BirthDate, Sex)
└── Study (StudyInstanceUID, StudyDate/Time, AccessionNumber, StudyDescription)
    └── Series (SeriesInstanceUID, Modality, SeriesNumber, SeriesDescription,
                FrameOfReferenceUID*, BodyPartExamined)
        └── Instance (SOPClassUID, SOPInstanceUID, InstanceNumber, + IOD-specific)
```

\*FrameOfReferenceUID formally sits at series level but semantically defines a spatial coordinate system — series sharing it are spatially comparable without registration.

An **IOD** (Information Object Definition) defines which modules (grouped attributes) an object type requires; the **SOP Class** = IOD + service. Module attributes are Type 1 (required, non-empty), 1C (conditional), 2 (required, may be empty), 2C, 3 (optional). When building objects, satisfy Type 1/2 exactly — validators and archives check.

## Data elements, tags, VRs

Element = tag (group,element) + VR + length + value. Common VRs and their traps:

| VR | Type | Trap |
|---|---|---|
| PN | Person name | 5 components separated by `^` (Family^Given^Middle^Prefix^Suffix); 3 groups (alphabetic=ideographic=phonetic) split by `=` |
| DA / TM / DT | Date/time | DA `YYYYMMDD`; TM `HHMMSS.FFFFFF`; no separators. Timezone via (0008,0201) |
| DS / IS | Decimal/integer string | Max 16 bytes for DS — beware precision loss serializing floats |
| LO / SH / LT / ST / UT | Strings | Length limits: LO 64, SH 16, LT 10240 — archives may truncate |
| UI | UID | ≤64 chars, digits and dots, no leading zeros in components |
| SQ | Sequence | Nested datasets (below) |
| OB / OW / OF / OD | Binary | Pixel data, LUTs |
| US / SS / UL / SL / FL / FD | Binary numerics | Watch signedness vs PixelRepresentation |
| AT | Attribute tag | Used in e.g. FrameIncrementPointer |

Group numbers: even = standard, odd = **private**. Private elements require a Private Creator element reserving the block (e.g. (0029,0010) = "SIEMENS CSA HEADER" reserves (0029,10xx)). Read vendor private data defensively; when writing your own, register a creator string and document the block in your conformance statement.

## Sequences

SQ items are full nested datasets, arbitrarily deep. Heavily used in Enhanced objects (per-frame functional groups), SR (content tree), and coded entries. Coded entries (Code Sequence macro) = CodeValue + CodingSchemeDesignator + CodeMeaning — match on value+scheme, never on meaning text.

## UIDs

- Format: dot-separated numeric components under a root (`2.25.` + UUID-derived integer is a valid self-generated scheme; a registered org root is cleaner for products).
- Generate fresh for every new instance/series/study you create. pydicom: `generate_uid()` (optionally with your prefix).
- **Never** copy SOPInstanceUID between objects, "increment" a UID, or embed PHI/meaning in UIDs.
- Well-known UIDs are constants: SOP classes (e.g. MR Image Storage `1.2.840.10008.5.1.4.1.1.4`, Enhanced MR `…4.1`, Secondary Capture `…7`), transfer syntaxes (below), meta SOP classes for verification/query-retrieve.

## File format & meta information

DICOM file (PS3.10) = 128-byte preamble + `DICM` + **File Meta Information** (group 0002, always explicit-VR little-endian) + dataset in the transfer syntax named by (0002,0010). Key meta elements: MediaStorageSOPClassUID/InstanceUID (must mirror the dataset's), TransferSyntaxUID, ImplementationClassUID. Files without preamble/meta ("raw datasets") exist in the wild — pydicom `dcmread(force=True)` reads them; fix by writing proper meta.

## Transfer syntaxes

| UID | Name | Notes |
|---|---|---|
| 1.2.840.10008.1.2 | Implicit VR Little Endian | Default for DIMSE; VRs come from the dictionary — private tags become UN |
| …1.2.1 | Explicit VR Little Endian | Preferred for files |
| …1.2.4.50 | JPEG Baseline (8-bit lossy) | |
| …1.2.4.70 | JPEG Lossless SV1 | Widest lossless-compressed support |
| …1.2.4.90 / .91 | JPEG 2000 lossless / lossy | |
| …1.2.4.201–203 | HTJ2K | Modern, fast; support still uneven |
| …1.2.5 | RLE Lossless | |

Compressed pixel data is **encapsulated**: fragments with a Basic Offset Table. Lossy compression must set LossyImageCompression (0028,2110) = "01" + ratio/method — and is generally inappropriate for primary diagnostic or quantitative-input data. When interoperating, uncompress rather than fight a receiver's missing codec.

## Pixel data

Meaning chain: stored values → (RescaleSlope/Intercept or Modality LUT) → modality values → (VOI LUT / WindowCenter+Width) → display. Quantitative work uses modality values; never bake windowing into stored pixels.

Consistency requirements: Rows/Columns match the buffer; BitsAllocated (8/16) ≥ BitsStored; HighBit = BitsStored−1; PixelRepresentation (0 unsigned/1 signed) matches the data; PhotometricInterpretation matches SamplesPerPixel (MONOCHROME2 with 1, RGB with 3 + PlanarConfiguration). MONOCHROME1 inverts display polarity — handle it when reading, avoid writing it.

pydicom: `ds.pixel_array` handles decoding (with pylibjpeg/gdcm plugins for compressed syntaxes); after modifying pixels set PixelData bytes AND the descriptive attributes together, and delete any out-of-date LUTs.

## Classic vs Enhanced multi-frame

**Classic**: one file per slice; series = ordered set of single-frame instances. Sorting by InstanceNumber is convention, by ImagePositionPatient (projected onto the normal) is correct.

**Enhanced** (e.g. Enhanced MR Image Storage): one instance, many frames + **functional groups** — Shared (attributes constant across frames) and Per-Frame sequences. Dimensions module declares the frame organization (e.g. spatial position × temporal position). Pros: atomic transfer, explicit dimensions, rich acquisition parameters. Cons: many PACS/viewers still handle them poorly — check the deployment environment before choosing to *emit* Enhanced; consuming both is mandatory for MR work since scanners ship both.

## Character sets

SpecificCharacterSet (0008,0005) declares encoding (default is ASCII-ish "ISO-IR 6"; `ISO_IR 100` Latin-1 and `ISO_IR 192` UTF-8 are common). Mismatch = mojibake names and failed queries. Emit UTF-8 (`ISO_IR 192`) for new objects unless the environment dictates otherwise.
