# DICOM Networking

## Contents
- [DIMSE fundamentals](#dimse-fundamentals)
- [The services](#the-services)
- [Query/Retrieve in practice](#queryretrieve-in-practice)
- [Storage commitment & MPPS](#storage-commitment--mpps)
- [Worklists](#worklists)
- [DICOMweb](#dicomweb)
- [Security](#security)
- [Debugging associations](#debugging-associations)

## DIMSE fundamentals

Classic DICOM networking runs DIMSE messages over an **association** negotiated between two Application Entities (AEs). The association proposes **presentation contexts** = (abstract syntax = SOP class) × (transfer syntaxes); the acceptor picks one transfer syntax per context or rejects it. Roles: SCU (user/initiator of a service) and SCP (provider). Identity is the AE Title (≤16 chars, uppercase convention) + host + port — most PACS require the calling AE title, IP, and port to be pre-registered, which is why "works from my machine" fails from the server.

## The services

| Service | Message | Purpose |
|---|---|---|
| Verification | C-ECHO | Connectivity/config test — always implement; always test first |
| Storage | C-STORE | Push instances |
| Query/Retrieve | C-FIND | Query by attributes at Patient/Study/Series/Instance level |
| | C-MOVE | Ask the SCP to C-STORE results to a *third* AE (by AE title — destination must be configured on the SCP) |
| | C-GET | Retrieve over the same association (fewer firewall issues, less widely supported) |
| Storage Commitment | N-ACTION/N-EVENT-REPORT | SCP confirms durable custody of instances |
| MPPS | N-CREATE/N-SET | Modality reports procedure step status |

## Query/Retrieve in practice

C-FIND uses matching keys (what you filter on) + return keys (empty attributes you want back). Query models: Patient Root vs Study Root (Study Root is what most PACS prefer). Rules that bite:

- Query at the right level: QueryRetrieveLevel + keys must correspond (STUDY-level query can't match on SeriesDescription).
- Matching types: single value, wildcard (`*`, `?` — not for UIDs), list of UIDs, ranges for dates/times (`20260101-20260812`).
- Return keys are not guaranteed — PACS support levels vary; required return attributes should come from a follow-up query at the lower level or from the retrieved objects themselves.
- **C-MOVE gotcha**: the destination AE title must exist in the SCP's config, and the mover opens a *new inbound* connection to the destination — your listener must be running, reachable, and accepting the offered contexts. Most "retrieve fails but query works" cases are this.

## Storage commitment & MPPS

If your product's workflow deletes or marks local data after send, use Storage Commitment rather than trusting C-STORE success — a successful store response is not a durability promise. MPPS matters mainly when acting like a modality in a scheduled workflow; many modern integrations skip it in favor of monitoring at the archive.

## Worklists

Modality Worklist (MWL, C-FIND on the worklist SOP class) feeds scheduled procedure data (patient demographics, accession, procedure codes) to acquisition or processing nodes — the right way to get authoritative demographics instead of retyping. Unified Procedure Step (UPS, including UPS-RS over web) is the modern task-queue flavor used by workflow orchestration (e.g., processing-task pull); support is growing but verify per site.

## DICOMweb

RESTful equivalents (PS3.18), increasingly the integration surface of choice:

| Service | Verb pattern | DIMSE analog |
|---|---|---|
| QIDO-RS | `GET /studies?PatientID=...`, `/studies/{uid}/series?...` | C-FIND |
| WADO-RS | `GET /studies/{uid}` (+ `/series/{uid}`, `/instances/{uid}`, `/frames/{n}`, `/metadata`, `/rendered`) | C-MOVE/C-GET |
| STOW-RS | `POST /studies` (multipart/related) | C-STORE |

Notes: JSON metadata (`/metadata`) uses the PS3.18 DICOM JSON model (tag-keyed, `vr` + `Value`); bulk data comes as multipart with content-type negotiation (`application/dicom`, or transfer-syntax-specific for frames); `/rendered` returns consumer formats (JPEG/PNG) — convenient for UI thumbnails, never for quantitative use. Auth is ordinary HTTP (OAuth2/bearer in modern deployments) — a major operational advantage over DIMSE. Client libraries: `dicomweb-client` (Python), Orthanc's plugin implements the server side.

## Security

DIMSE has no built-in auth beyond AE-title allow-listing — treat it as trusted-network-only, tunneled (VPN) or wrapped in TLS (many PACS now support DICOM-TLS; dcmtk `+tls` options / pynetdicom TLS context). DICOMweb: TLS always, OAuth2/OIDC where available. Never expose a DIMSE port to an untrusted network. PHI is in every message — logging must redact (dump headers without patient module in production logs).

## Debugging associations

Escalation ladder:

1. `echoscu -v <host> <port> -aec <CALLED_AE> -aet <CALLING_AE>` — verifies TCP + AE config. Refused association → wrong AE titles or IP not allow-listed.
2. Association accepted but context rejected → the SCP doesn't accept the SOP class or transfer syntax you proposed. Propose Explicit+Implicit VR LE for maximum compatibility; decompress before sending if the SCP rejects compressed syntaxes.
3. C-STORE fails with status → decode it: 0x0000 success; 0xB000-ish warnings (coercion/elements discarded — the PACS changed your data, look at what); 0xA7xx out of resources; 0xC000-range unable to process (often IOD validation failure — run dciodvfy on the object).
4. Wireshark's DICOM dissector, or `storescu -d`/pynetdicom debug logging, shows the negotiation when all else fails.
