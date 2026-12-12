# Orthanc REST API

Base: `http://host:8042`, HTTP Basic auth. Full reference: Orthanc Book + the OpenAPI at `/tools/openapi` (self-documenting — query the running server rather than guessing).

## Contents
- [IDs and lookup](#ids-and-lookup)
- [Browsing & metadata](#browsing--metadata)
- [Upload & download](#upload--download)
- [Search (tools/find)](#search-toolsfind)
- [DIMSE via REST](#dimse-via-rest)
- [Modify & anonymize](#modify--anonymize)
- [Jobs](#jobs)
- [Changes feed](#changes-feed)
- [Metadata & attachments](#metadata--attachments)
- [Admin tools](#admin-tools)

## IDs and lookup

Orthanc IDs (SHA-1-style, with dashes) key all REST paths. Translate DICOM UIDs:

```bash
curl -u u:p -X POST http://localhost:8042/tools/lookup -d '1.2.840.113…'   # → [{"Type":"Study","ID":"<orthanc-id>",…}]
```

Every resource exposes its DICOM identity: `GET /studies/{id}` → `MainDicomTags`, `PatientMainDicomTags`, child lists.

## Browsing & metadata

```
GET /patients | /studies | /series | /instances          # all IDs (paginate: ?since=&limit=)
GET /studies/{id}                                         # resource + children
GET /studies/{id}/series ; /series/{id}/instances         # expanded children (?expand)
GET /instances/{id}/tags?simplify                         # full header, human keys
GET /instances/{id}/simplified-tags                       # same
GET /instances/{id}/metadata                              # Orthanc-side metadata (below)
GET /studies/{id}/shared-tags?simplify                    # tags constant across the study
GET /studies/{id}/statistics                              # size, counts
```

## Upload & download

```bash
curl -u u:p -X POST http://localhost:8042/instances --data-binary @file.dcm       # one file
# folder: loop, or POST a zip to /instances — Orthanc unpacks archives
GET /instances/{id}/file                    # original DICOM file
GET /studies/{id}/archive                   # zip of the study (also /media for DICOMDIR)
POST /tools/create-dicom                    # build a DICOM from JSON (+ PixelData as data URI) — handy for fixtures
```

## Search (tools/find)

Server-side search with DICOM-style matching:

```bash
curl -u u:p -X POST http://localhost:8042/tools/find -d '{
  "Level": "Study",
  "Query": {"PatientID": "12345", "StudyDate": "20260101-20260812", "ModalitiesInStudy": "MR"},
  "Expand": true, "Limit": 100
}'
```

Wildcards `*`/`?` work in string tags. `"CaseSensitive": false` for PN matching.

## DIMSE via REST

Registered modalities (aliases from `DicomModalities`) are driven entirely over REST:

```bash
GET  /modalities                                        # aliases
POST /modalities/pacs/echo                              # C-ECHO
POST /modalities/pacs/store   -d '["<orthanc-id>", …]'  # C-STORE resources to remote
POST /modalities/pacs/query   -d '{"Level":"Study","Query":{"PatientID":"123*"}}'   # C-FIND
# → returns query id; then:
GET  /queries/{qid}/answers?expand
POST /queries/{qid}/answers/{n}/retrieve -d '{"TargetAet":"ORTHANC"}'               # C-MOVE the answer here
POST /modalities/pacs/move   -d '{"Level":"Study","Resources":[{"StudyInstanceUID":"1.2…"}],"TargetAet":"ORTHANC"}'
```

Store/move accept `"Asynchronous": true` → returns a job ID (use it for anything big).

## Modify & anonymize

```bash
POST /studies/{id}/modify -d '{
  "Replace": {"StudyDescription": "PROCESSED", "SeriesDescription": "SUB"},
  "Remove": ["InstitutionName"],
  "KeepSource": true, "Force": false
}'
POST /studies/{id}/anonymize -d '{
  "DicomVersion": "2023b",                 # PS3.15 profile edition Orthanc applies
  "Keep": ["StudyDescription", "SeriesDescription"],
  "Replace": {"PatientName": "SUBJ-001", "PatientID": "SUBJ-001"},
  "KeepPrivateTags": false
}'
```

Both create *new* resources (new UIDs handled correctly, cross-references remapped) and return the new ID; they run as jobs for big resources. `Force: true` is required to modify identity tags (PatientID etc.) — deliberate friction, respect what it implies. Anonymization here covers header profiles — burned-in pixel PHI is still on you (see dicom-expert skill).

## Jobs

Long operations (archives, big stores/moves, modifications) are jobs:

```
GET  /jobs?expand                    # states: Pending/Running/Success/Failure/Paused
GET  /jobs/{id}
POST /jobs/{id}/cancel | /pause | /resume | /resubmit
```

Poll jobs rather than holding synchronous HTTP connections open; set `"Synchronous": false`/`"Asynchronous": true` in the originating call.

## Changes feed

The integration backbone — an ordered log of everything that happens:

```bash
GET /changes?since=0&limit=100
# → {"Changes":[{"ChangeType":"NewInstance","ID":"…","Seq":42,…},
#               {"ChangeType":"StableStudy","ID":"…","Seq":57,…}], "Last": 57, "Done": true}
```

Poll with `since=<Last>` (persist the cursor). Key types: `NewInstance`, `NewSeries`, `NewStudy`, `StableSeries`, `StableStudy`, `Deleted`, `ModifiedStudy`. External processors should key off **Stable\*** events; Lua/Python plugins get the same events in-process without polling.

## Metadata & attachments

Orthanc can store your data alongside DICOM:

- **Metadata**: small strings per resource. User-defined slots 1024–65535: `PUT /studies/{id}/metadata/4001 -d 'processed-v1.2'`. Perfect for pipeline state (processed/failed/sent).
- **Attachments**: arbitrary blobs per resource (`PUT /studies/{id}/attachments/{name}`). Useful for sidecar results (JSON reports) tied to the study lifecycle (deleted with it).

## Admin tools

```
GET  /system                        # version, name, DB, plugin-relevant flags
GET  /plugins ; /plugins/{name}
GET  /statistics                    # totals
POST /tools/reset                   # restart Orthanc (CI: wipe with fresh volume instead)
POST /tools/execute-script          # run Lua remotely (if enabled — disable in prod)
GET  /tools/now ; /tools/generate-uid?level=instance
POST /tools/bulk-delete -d '{"Resources":[…]}'
```
