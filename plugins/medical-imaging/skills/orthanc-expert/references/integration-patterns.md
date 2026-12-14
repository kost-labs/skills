# Integration Patterns

## Contents
- [Auto-routing (DICOM router)](#auto-routing-dicom-router)
- [Processing pipeline pattern](#processing-pipeline-pattern)
- [Orthanc peers](#orthanc-peers)
- [CI / test-infrastructure patterns](#ci--test-infrastructure-patterns)
- [Production hardening checklist](#production-hardening-checklist)

## Auto-routing (DICOM router)

Orthanc as a store-and-forward router between modalities and one or more destinations:

- Simple rules → Lua `OnStoredInstance` + `SendToModality`/`SendToPeer`.
- Add resilience: route on **StableSeries/StableStudy** instead of per-instance (fewer, bigger transfers), use asynchronous store jobs, and mark completion in metadata so retries are idempotent.
- Rolling-buffer router: `MaximumStorageSize` + `"MaximumStorageMode": "Recycle"` keeps the node self-cleaning; only recycle *after* confirming forward success (check job status before relying on recycle).
- Failure handling: jobs surface failures in `/jobs` — poll and alert; `/tools/log-level` bump during incidents.

## Processing pipeline pattern

The canonical "algorithm node beside the PACS" shape (scanner → Orthanc → processing → PACS):

1. Scanner/PACS sends series to Orthanc (C-STORE, port 4242).
2. **StableStudy** fires (tune `StableAge` to the modality's sending behavior — dynamic MR studies trickle; 60–120s is typical).
3. Python callback (or external worker on `/changes`) validates the study is processable (required series present — query `/studies/{id}/series` MainDicomTags), then enqueues.
4. Worker pulls files (`GET /instances/{id}/file` or WADO-RS), computes derived series (see dicom-expert skill for correct derived-object creation), uploads results back (`POST /instances`).
5. Route results onward: `POST /modalities/pacs/store` (async job) with the new series' IDs.
6. Record state in resource metadata (`processed`, `sent`, versions) and/or labels — the audit trail for support.

Design rules: workers are stateless (Orthanc holds the data + state), every step idempotent (re-processing a study must not duplicate output — check for existing derived series first via SeriesDescription/metadata), and the pipeline must tolerate partial studies (reject with a logged reason rather than half-process).

## Orthanc peers

Peers = other Orthanc servers reached over HTTP(S) REST instead of DIMSE:

```jsonc
"OrthancPeers": {
  "cloud": {"Url": "https://central.example:8042/", "Username": "sync", "Password": "…"}
}
```

`POST /peers/cloud/store -d '["<id>",…]'`. Advantages over DIMSE between Orthancs: TLS + auth for free, survives NAT/proxies, preserves Orthanc metadata optionally, and the **transfers accelerator plugin** parallelizes for WAN speed. Standard topology: edge Orthanc at each site → central Orthanc, peers over HTTPS.

## CI / test-infrastructure patterns

- **Ephemeral per-suite server**: compose service (or testcontainers) with pinned image; healthcheck on `/system`; tmpfs for storage → fast, disposable.
- **Fixtures**: seed with `POST /instances` from a golden-data folder, or generate synthetic instances via `/tools/create-dicom`. Keep vendor-quirk samples (de-identified) as regression anchors.
- **Integration assertions**: store → poll `/changes` for StableStudy → run pipeline → assert derived series exist with expected MainDicomTags → retrieve and validate pixel/geometry round-trip.
- **DIMSE testing**: register the app under test in `DicomModalities`; drive C-STORE/C-FIND both directions; assert rejection behavior with `ReceivedInstanceFilter` off/on.
- **Reset between tests**: fresh volumes beat `/tools/reset` (which restarts, not wipes); or `POST /tools/bulk-delete` of everything.
- Run the same compose file locally and in CI — Orthanc's small footprint makes "prod-shaped" tests cheap.

## Production hardening checklist

- [ ] Pin image versions; upgrade deliberately (read the changelog — index DB migrations happen).
- [ ] PostgreSQL index (+ tested backup/restore of DB **and** storage area together — they must stay consistent).
- [ ] TLS everywhere users touch: reverse proxy with OIDC/SSO, authorization plugin for fine-grained access; Basic-auth service accounts rotated.
- [ ] `DicomCheckCalledAet` + `DicomCheckModalityHost` on; DIMSE port firewalled to known peers.
- [ ] `RemoteAccessAllowed` reviewed; `/tools/execute-script` disabled (`"ExecuteLuaEnabled": false`).
- [ ] Resource limits: `ConcurrentJobs`, `MaximumStorageSize` policy, disk alerts before Orthanc hits the wall.
- [ ] Logs shipped (stdout in docker) with PHI-aware retention; `/changes` cursor consumers monitored for lag.
- [ ] Verbose logging path rehearsed (`--verbose`, `/tools/log-level`) for incident debugging.
- [ ] If part of a regulated product: Orthanc is SOUP — version pinned, anomaly list reviewed per release, role documented in architecture (see design-history-authoring skill).
