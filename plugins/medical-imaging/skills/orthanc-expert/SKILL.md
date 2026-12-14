---
name: orthanc-expert
description: >-
  Expert guidance for Orthanc, the open-source DICOM server — configuration,
  REST API, Lua and Python plugins, auto-routing, DICOMweb, peers, viewers,
  PostgreSQL/object storage, and using Orthanc as test infrastructure or a
  production imaging component. Use this skill whenever the user mentions
  Orthanc, needs a lightweight PACS/DICOM server for development or CI, wants
  to auto-route or auto-process studies as they arrive, needs a DICOMweb
  gateway in front of legacy systems, is debugging Orthanc configuration or
  plugin behavior, or is integrating an imaging pipeline with Orthanc's REST
  API. Trigger it alongside dicom-expert when the DICOM question involves a
  server rather than files or protocol details.
---

# Orthanc Expert

Orthanc is the Swiss-army-knife DICOM server: a full DIMSE SCP/SCU, a clean REST API over everything it stores, DICOMweb via plugin, and event hooks (Lua/Python) that turn it into an imaging automation platform. Current stable is 1.13.1 (Nov 2026; the 1.13 line started with 1.13.0 in Aug 2026, older deployments may still be on 1.12.x) — check `GET /system` for the running version and don't assume features from newer releases exist on older deployments.

## How to use this skill

| Task | Reference file |
|---|---|
| Installation, docker images, configuration.json, storage, auth, TLS | `references/configuration.md` |
| REST API: browsing, upload, query/retrieve, modify/anonymize, jobs, changes feed | `references/rest-api.md` |
| Lua callbacks, Python plugin, the official plugin ecosystem | `references/plugins-and-scripting.md` |
| Auto-routing, processing pipelines, peers, CI patterns, production hardening | `references/integration-patterns.md` |

## Mental model

Four things to hold onto and the rest falls into place:

1. **Orthanc IDs ≠ DICOM UIDs.** Every resource (patient/study/series/instance) has an Orthanc ID — a SHA-1 derived from DICOM identifiers — used in all REST paths (`/studies/{orthanc-id}`). Translate with `/tools/lookup` (DICOM UID → Orthanc ID) or read `MainDicomTags` off the resource. Mixing these up is the #1 beginner error.
2. **Everything is REST-first.** The UI (Orthanc Explorer / OE2) is just a client of the same API you script against. Anything you can click, you can `curl`.
3. **Events drive automation.** New instance/series/study stored → Lua callback or Python `ChangeType` event or `/changes` polling → your logic (route, process, tag, delete). "Stable" events (StableStudy/StableSeries — no new instances for `StableAge` seconds) are the right trigger for whole-study processing; per-instance events fire too early for that.
4. **Plugins are where the power is.** Core Orthanc is deliberately small; DICOMweb, PostgreSQL, object storage, advanced auth, viewers, Python are all official plugins loaded via config.

## Working defaults

- **Docker**: `orthancteam/orthanc` for anything ops-like (env-var config, frequent updates, OE2, ARM64); `jodogne/orthanc-plugins` for quick experiments. Pin image versions.
- **Index DB**: SQLite (default) is fine for dev/CI and small single-node use; PostgreSQL plugin for anything production or concurrent.
- **Config in version control**, secrets injected via env vars (`ORTHANC__<SECTION>__<KEY>` style in orthancteam images, or `ORTHANC_JSON` overlay).
- **Never expose Orthanc's HTTP or DICOM port directly to an untrusted network** — reverse-proxy HTTP with TLS + real auth (authorization plugin or proxy-level SSO), and keep DIMSE on trusted networks/VPN.
- Set `"DicomAlwaysStore": true/false` and `"OverwriteInstances"` deliberately; defaults surprise people re-sending modified instances. Since 1.13.0 `OverwriteInstances` takes `"Never"`/`"Always"`/`"IfChanged"` (booleans still accepted: true = Always, false = Never).
- For test/CI usage: `AuthenticationEnabled: true` even in dev (habits), seed via REST, reset state between suites with a fresh container/volume or by deleting resources over REST (`POST /tools/reset` only restarts Orthanc and reloads config — it does not wipe data), tmpfs storage for speed.

## Debugging heuristics

Store from a modality fails → check `DicomModalities` registration both directions + `DicomCheckCalledAet`; watch `--verbose` logs during the attempt. REST returns 404 for a study you can see in the UI → you're using a DICOM UID where an Orthanc ID belongs (`/tools/lookup`). C-MOVE to Orthanc does nothing → the *sender's* config must know Orthanc's AE title/host/port as a destination. Slow with large studies → SQLite contention or spinning-disk storage; move index to PostgreSQL, consider `StorageCompression`. Plugin "not loading" → check `Plugins` paths in config and the startup log line-by-line — Orthanc logs every plugin it loads or rejects with the reason.
