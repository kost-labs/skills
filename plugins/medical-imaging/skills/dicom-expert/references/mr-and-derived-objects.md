# MR, Dynamic Studies & Derived Objects

## Contents
- [MR image objects](#mr-image-objects)
- [Dynamic / temporal acquisitions](#dynamic--temporal-acquisitions)
- [Creating derived images](#creating-derived-images)
- [Choosing the right IOD for algorithm output](#choosing-the-right-iod-for-algorithm-output)
- [Segmentation (SEG)](#segmentation-seg)
- [Parametric maps](#parametric-maps)
- [Structured Reports (SR)](#structured-reports-sr)
- [Presentation states (GSPS)](#presentation-states-gsps)
- [Registration objects](#registration-objects)

## MR image objects

Two families: **MR Image Storage** (classic, single-frame, 1.2.840.10008.5.1.4.1.1.4) and **Enhanced MR Image Storage** (multi-frame, `…4.1`). Key MR attributes: ScanningSequence/SequenceVariant (classic) or the richer Enhanced acquisition modules; EchoTime, RepetitionTime, InversionTime, FlipAngle; MagneticFieldStrength; ContrastBolusAgent + administration attributes for post-contrast series. Fat-sat, subtraction flags, and vendor sequence names often hide in private tags — map per-vendor defensively and keep the mapping table under version control.

## Dynamic / temporal acquisitions

Dynamic contrast-enhanced (DCE) studies produce repeated volumes over time. Identification signals, in rough reliability order: TemporalPositionIdentifier / NumberOfTemporalPositions (classic), Dimension organization with a temporal dimension (Enhanced), AcquisitionTime/ContentTime clustering, TriggerTime, series splits (some scanners emit each phase as its own series, others one series with all phases). **Never assume one convention** — write a phase-detection step that tries the explicit attributes first and falls back to time-clustering, and validate the detected phase count against protocol expectations. Classify phases (pre-contrast, early/peak post, late/delayed) by timing relative to contrast administration, not by series description text — descriptions are free text and lie.

## Creating derived images

For any computed image (subtraction, MIP, reformat, fused/parametric color map) the recipe:

1. **New identity**: fresh SOPInstanceUIDs, fresh SeriesInstanceUID, same StudyInstanceUID and patient module (byte-identical to source).
2. **ImageType** = `DERIVED\SECONDARY\<flavor>` (e.g. `\SUBTRACTION`, `\PROJECTION IMAGE` conventions vary — be consistent and document).
3. **Provenance**: SourceImageSequence referencing source SOP instances (class + instance UIDs, and PurposeOfReferenceCode), DerivationDescription (human-readable), DerivationCodeSequence (coded, e.g. (113072, DCM, "Multiplanar reformatting")).
4. **Geometry**: recompute ImagePositionPatient/Orientation/PixelSpacing for the derived frame geometry. Same FrameOfReferenceUID iff coordinates still refer to the source frame of reference (true for subtraction of registered volumes; a MIP projection has collapsed geometry — omit position/orientation claims you can't honor rather than emitting wrong ones).
5. **Value semantics**: subtraction can go negative — signed pixels or an offset via RescaleIntercept; document which. Set WindowCenter/Width to something clinically sensible; the first impression of your output IS its default windowing.
6. **Series conventions**: deterministic SeriesDescription (e.g. `SUB (dyn2 - pre)`, `MIP SAG SUB`), SeriesNumber in a reserved range (e.g. source series + 1000-block), consistent across the product so hanging protocols can target it.

## Choosing the right IOD for algorithm output

| Output | Right IOD | Anti-pattern |
|---|---|---|
| Grayscale derived volume (subtraction, reformat) | Same modality IOD as source (MR Image / Enhanced MR) | Secondary Capture — loses modality semantics, geometry trust, quantitative meaning |
| Projection/rendered view for review | Modality IOD if geometry meaningful; SC only for true screenshots | |
| Binary/probabilistic region masks | Segmentation (SEG) | Burned-in overlays on copies of source |
| Quantitative voxel maps (SER, kinetics, ADC-like) | Parametric Map IOD (or Enhanced MR with Real World Value Mapping) | RGB screenshots of colormapped data — kills quantitation |
| Findings, measurements, CAD marks | SR (TID 1500 Measurement Report; mammography/CAD templates where applicable) | Text in SeriesDescription or private tags |
| Annotations/markup for display | GSPS | Burned-in pixels (unless explicitly a "burned-in" export product) |

Fallback reality: if target viewers can't render SEG/Parametric Map/GSPS, you may *additionally* emit burned-in SC/derived-image presentations for humans — but keep the semantic object as the primary output and mark burned-in versions clearly (BurnedInAnnotation = YES where applicable).

## Segmentation (SEG)

Segmentation Storage (`…66.4`): multi-frame; each segment has SegmentSequence entry (number, label, coded category/type — SCT codes, algorithm type AUTOMATIC/SEMIAUTOMATIC/MANUAL, algorithm name/version). BINARY (1 bit/frame) or FRACTIONAL. Frames reference source geometry via Per-Frame functional groups + FrameOfReferenceUID. Use **highdicom** — hand-rolled SEG is the most commonly malformed object in the wild. Include algorithm identification: it's your audit trail in clinical use.

## Parametric maps

Parametric Map Storage (`…30`): floating-point or scaled-integer voxel values + **Real World Value Mapping** (quantity code + units UCUM code + mapping) so values are self-describing. This is the semantically correct home for kinetic/enhancement-ratio maps. Adoption is uneven — verify the deployment's viewers; the fallback is Enhanced/classic MR with RWVM plus an SC colormapped presentation.

## Structured Reports (SR)

SR encodes findings as a tree of content items (containers, coded concepts, measurements, image references with spatial coordinates). Templates (TIDs) constrain structure — TID 1500 (Measurement Report) is the modern general choice; mammography CAD SR (TID 4000-series) where the workflow expects it. Measurements carry coded concept + value + UCUM units + optional derivation and image reference (SCOORD on a specific frame). SRs are what downstream systems can *parse* — a finding that exists only as burned-in pixels or free text is invisible to the enterprise. highdicom builds TID 1500 correctly.

## Presentation states (GSPS)

Grayscale Softcopy Presentation State (`…11.1`): non-destructive display instructions — graphic annotations (text, polylines, ellipses), displayed area, windowing, spatial transforms — referencing source images. Right choice for reviewable marks that must not alter pixels. Viewer support is good for basics; complex graphics vary — test the target viewers.

## Registration objects

Spatial Registration (`…66.1`, rigid: matrices) and Deformable Spatial Registration (`…66.3`) record transforms between frames of reference. If your pipeline registers series before subtraction, emitting the registration object (or at least recording the transform in your own provenance store) is what makes downstream measurement claims defensible. If you resample a series into another's frame of reference, the resampled result may share that FrameOfReferenceUID; document the resampling in derivation attributes.
