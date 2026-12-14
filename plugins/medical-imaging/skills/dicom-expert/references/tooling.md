# Tooling & Recipes

## Contents
- [Library/tool selection](#librarytool-selection)
- [pydicom recipes](#pydicom-recipes)
- [pynetdicom recipes](#pynetdicom-recipes)
- [dcmtk command cookbook](#dcmtk-command-cookbook)
- [Orthanc as test infrastructure](#orthanc-as-test-infrastructure)
- [Test data sources](#test-data-sources)

## Library/tool selection

| Need | Tool |
|---|---|
| Read/write/edit files (Python) | pydicom (+ pylibjpeg / gdcm for compressed pixel data) |
| Network SCU/SCP (Python) | pynetdicom |
| Standards-correct SEG / SR (TID 1500) / Parametric Map creation | highdicom |
| DICOMweb client | dicomweb-client |
| CLI inspect/modify/convert | dcmtk (dcmdump, dcmodify, dcmconv, dcmdjpeg) |
| IOD validation | dciodvfy (dicom3tools); dcmtk dcmcheck-alikes |
| C#/.NET | fo-dicom |
| C++ | dcmtk libraries or gdcm |
| JS (viewer stack) | cornerstone3d + dcmjs (OHIF ecosystem) |
| Test PACS | Orthanc (light, scriptable) / dcm4chee-arc (enterprise-like) |
| De-identification | pydicom deid, gdcm anon, DicomCleaner |

## pydicom recipes

```python
import pydicom
from pydicom.uid import generate_uid, ExplicitVRLittleEndian

ds = pydicom.dcmread(path)                    # force=True for raw datasets
arr = ds.pixel_array                          # decodes per transfer syntax
print(ds)                                     # full dump; ds.SeriesDescription etc.

# Modify pixels safely: data + descriptors together
ds.PixelData = new_arr.astype('int16').tobytes()
ds.Rows, ds.Columns = new_arr.shape
ds.BitsAllocated = ds.BitsStored = 16; ds.HighBit = 15
ds.PixelRepresentation = 1                    # signed
for t in ('WindowCenter','WindowWidth'): ds.pop(t, None)  # stale LUT/windows out

# New derived instance identity
ds.SOPInstanceUID = generate_uid()
ds.file_meta.MediaStorageSOPInstanceUID = ds.SOPInstanceUID
ds.file_meta.TransferSyntaxUID = ExplicitVRLittleEndian
ds.save_as(out, enforce_file_format=True)
```

Sequences: `ds.SourceImageSequence = [Dataset(), ...]`; private tags: `ds.private_block(0x00E1, "MYCOMPANY", create=True).add_new(0x01, 'LO', 'value')`. Sorting a classic series correctly:

```python
import numpy as np
def sort_key(d):
    ipp = np.array(d.ImagePositionPatient, float)
    iop = np.array(d.ImageOrientationPatient, float)
    normal = np.cross(iop[:3], iop[3:])
    return float(np.dot(ipp, normal))
slices.sort(key=sort_key)
```

## pynetdicom recipes

```python
from pynetdicom import AE, evt, AllStoragePresentationContexts
from pynetdicom.sop_class import Verification, StudyRootQueryRetrieveInformationModelFind

# SCU: echo then find
ae = AE(ae_title='MYAPP')
ae.add_requested_context(Verification)
assoc = ae.associate('pacs.host', 104, ae_title='PACS')
if assoc.is_established:
    print(assoc.send_c_echo())
    assoc.release()

# SCP: storage listener
def on_store(event):
    ds = event.dataset; ds.file_meta = event.file_meta
    ds.save_as(f"in/{ds.SOPInstanceUID}.dcm", enforce_file_format=True)
    return 0x0000
ae = AE(ae_title='MYSTORE')
ae.supported_contexts = AllStoragePresentationContexts
ae.start_server(('', 11112), evt_handlers=[(evt.EVT_C_STORE, on_store)])
```

Debug negotiation: `from pynetdicom import debug_logger; debug_logger()`.

## dcmtk command cookbook

```bash
dcmdump file.dcm                              # header dump (+P PatientName to grep a tag)
dcmdump +P 0020,000e *.dcm | sort -u          # unique series UIDs in a folder
echoscu -v -aet ME -aec PACS host 104         # connectivity test
storescu -v -aet ME -aec PACS host 104 *.dcm  # push (-xs propose only explicit LE)
findscu -v -S -aet ME -aec PACS host 104 \
  -k QueryRetrieveLevel=STUDY -k PatientID=12345 -k StudyInstanceUID=  # study query
movescu -v -S -aet ME -aec PACS -aem MYSTORE host 104 \
  -k QueryRetrieveLevel=STUDY -k StudyInstanceUID=1.2.3...             # retrieve to MYSTORE
dcmodify -i "(0008,103E)=NEW DESC" file.dcm   # in-place edit (backup made)
dcmdjpeg compressed.dcm plain.dcm             # decompress JPEG family
dcmconv +te implicit.dcm explicit.dcm         # transfer syntax convert
dciodvfy file.dcm                             # IOD validation (dicom3tools)
```

## Orthanc as test infrastructure

```bash
docker run -p 8042:8042 -p 4242:4242 \
  -e ORTHANC__REGISTERED_USERS='{"dev":"dev"}' \
  -e DICOM_WEB_PLUGIN_ENABLED=true orthancteam/orthanc   # env-var config is an orthancteam image feature; pin a version
```

- DIMSE on 4242 (AE ORTHANC), REST + web UI on 8042, DICOMweb plugin at `/dicom-web/`.
- REST for tests: `POST /instances` (upload), `/studies/{id}` (browse), `/modalities/{m}/store` (C-STORE out). Reset between suites with a fresh container/volume or REST deletes — `/tools/reset` only restarts Orthanc, it does not wipe stored data.
- Configure your app as a modality in Orthanc config to test C-MOVE destinations.
- CI pattern: docker-compose Orthanc + seed fixtures via REST + run integration tests (store → query → retrieve → assert round-trip fidelity).

## Test data sources

- TCIA (The Cancer Imaging Archive) — large public collections incl. breast MRI (with DUAs per collection).
- pydicom's bundled test files (`pydicom.data.get_testdata_file`) — edge-case syntaxes.
- dcmtk/gdcm test suites — pathological encodings.
- Your own golden fixtures: keep per-vendor, de-identified acquisition samples under version control (or artifact storage) as regression anchors — synthetic data never covers vendor quirks.
