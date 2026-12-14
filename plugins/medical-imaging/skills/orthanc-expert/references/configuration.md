# Orthanc Configuration

## Contents
- [Installation options](#installation-options)
- [Configuration mechanics](#configuration-mechanics)
- [Core settings that matter](#core-settings-that-matter)
- [DICOM networking config](#dicom-networking-config)
- [Storage](#storage)
- [Authentication & TLS](#authentication--tls)
- [Docker compose baseline](#docker-compose-baseline)

## Installation options

- **Docker (recommended)**: `orthancteam/orthanc` (ops-friendly: env-var config, OE2 UI, monthly updates, ARM64) or `jodogne/orthanc[-plugins|-python]` (upstream, JSON-config-centric).
- Native packages: Debian/Ubuntu (`apt install orthanc`), Windows installers, macOS builds. Fine for workstations; containers win for reproducibility.
- Verify what's running: `curl -u user:pass http://localhost:8042/system` → version, plugins expected via `/plugins`.

## Configuration mechanics

Orthanc reads one or more JSON config files (`orthanc /etc/orthanc/` loads every `.json` in the folder — split config by concern: `orthanc.json`, `dicomweb.json`, `postgresql.json`). Priority quirks: later files override earlier keys at the *top level* only.

`orthancteam/orthanc` images additionally map env vars: `ORTHANC__DICOM_WEB__ENABLE=true` → `{"DicomWeb": {"Enable": true}}` (double underscore = nesting, key names upper-snake). Secrets (`ORTHANC__POSTGRESQL__PASSWORD`) belong in env/secret stores, not committed JSON. Full merged config is logged at startup at verbose level — the definitive answer to "what is it actually running with".

## Core settings that matter

```jsonc
{
  "Name": "RESEARCH-PACS",            // display name
  "HttpPort": 8042,
  "DicomAet": "ORTHANC",              // this server's AE title
  "DicomPort": 4242,
  "RemoteAccessAllowed": true,        // false binds HTTP to localhost only
  "AuthenticationEnabled": true,
  "RegisteredUsers": {"alice": "s3cret"},   // prefer env injection; 1.13+ refuses to start if empty while auth + remote access are on
  "OverwriteInstances": "Never",      // 1.13+: "Never" | "Always" | "IfChanged" (booleans still accepted: true = Always)
  "MaximumStorageSize": 0,            // MB; 0 = unlimited. Pair with MaximumPatientCount
  "MaximumStorageMode": "Recycle",    // Recycle (oldest-out) or Reject
  "StableAge": 60,                    // seconds of quiet before StableStudy/Series fires
  "StorageCompression": false,        // zlib on disk; CPU/space tradeoff
  "Plugins": ["/usr/share/orthanc/plugins"],
  "LuaScripts": ["/etc/orthanc/autoroute.lua"],
  "DicomModalities": {},              // see below
  "OrthancPeers": {}                  // see integration-patterns.md
}
```

Also know: `HttpTimeout`, `DicomScuTimeout`/`DicomScpTimeout` (raise for slow modalities/large studies), `ConcurrentJobs` (default 2 — raise for heavy routing), `IngestTranscoding` (force stored transfer syntax, e.g. `"1.2.840.10008.1.2.1"` to normalize everything to Explicit LE on ingest — very handy when downstream tooling hates compressed syntaxes), `DefaultEncoding`, `UnknownSopClassAccepted`.

1.13.0 changes worth knowing when upgrading: Orthanc refuses to start when `AuthenticationEnabled` and `RemoteAccessAllowed` are both true and `RegisteredUsers` is empty (no more open-by-accident remote instances); `IngestTranscoding` to a compressed syntax no longer touches objects without pixel data (SR, RTSTRUCT, encapsulated PDF); `LoaderThreads`/`ZipLoaderThreads` are gone from the default config (kept only for backward compatibility); Prometheus `orthanc_jobs_completed`/`_success`/`_failed` were replaced by `orthanc_jobs_total_*` counters — update dashboards.

## DICOM networking config

Remote nodes Orthanc talks to (as SCU) or validates (as SCP) are declared in `DicomModalities`:

```jsonc
"DicomModalities": {
  "pacs":    ["HOSPPACS", "pacs.hospital.org", 104],
  "scanner": {"AET": "MRSCANNER1", "Host": "10.0.0.5", "Port": 104,
              "AllowStore": true, "AllowFind": true, "AllowMove": true, "AllowEcho": true}
}
```

- The key ("pacs") is the alias used in REST calls (`/modalities/pacs/store`).
- `DicomCheckCalledAet: true` makes Orthanc reject associations not addressed to its own AET.
- `DicomCheckModalityHost` ties inbound calling-AETs to registered IPs — enable in anything beyond a dev sandbox.
- Remember C-MOVE geometry: for another node to MOVE to Orthanc, *that node's* config needs Orthanc registered as a destination; Orthanc's own `DicomModalities` doesn't help there.

## Storage

- Default: filesystem `StorageDirectory` (attachments) + SQLite `IndexDirectory`. Keep them on fast local disk; both on the same volume is fine for small nodes.
- **PostgreSQL plugin**: moves the index (and optionally storage) to PostgreSQL — required for concurrency, sane backups, and any multi-container setup. Config block `"PostgreSQL": {"EnableIndex": true, "EnableStorage": false, "Host": ..., ...}` — index in PG + files on disk/S3 is the common production split.
- **Object storage plugins** (S3/Azure/GCS, from orthancteam): attachments to a bucket; pair with PG index. Ideal for cloud deploys and effectively unlimited storage.
- Housekeeping: `MaximumStorageSize` + `Recycle` turns Orthanc into a rolling buffer (great for edge/router nodes); or explicit deletion policies via Lua/Python after successful forwarding.

## Authentication & TLS

- Built-in: HTTP Basic (`RegisteredUsers`). Sufficient for dev and internal tooling; not a user-management system.
- **Authorization plugin**: delegates per-request authorization to an external web service / validates tokens — the building block for SSO-fronted or multi-tenant setups (pairs with orthancteam's `orthanc-auth-service`).
- Reverse proxy pattern (recommended for anything user-facing): nginx/traefik/Caddy terminates TLS, handles SSO (OIDC), forwards to Orthanc on localhost; Orthanc keeps Basic auth as a second layer for service accounts.
- DICOM TLS: supported (`DicomTlsEnabled`, certificate settings) but partner-node support varies; VPN-level protection is the pragmatic norm.
- HTTPS direct from Orthanc (`SslEnabled`, `SslCertificate`) works but proxies are more flexible.

## Docker compose baseline

```yaml
services:
  orthanc:
    image: orthancteam/orthanc:latest        # pin a version in real use
    ports: ["8042:8042", "4242:4242"]
    environment:
      ORTHANC__NAME: "DEV-PACS"
      ORTHANC__DICOM_AET: "ORTHANC"
      ORTHANC__REGISTERED_USERS: '{"dev": "dev"}'   # required on 1.13+ when auth + remote access are on
      ORTHANC__DICOM_WEB__ENABLE: "true"
      ORTHANC__POSTGRESQL__HOST: "db"
      ORTHANC__POSTGRESQL__PASSWORD_FILE: /run/secrets/pg
    volumes: ["orthanc-storage:/var/lib/orthanc/db"]
    depends_on: [db]
  db:
    image: postgres:16
    environment: {POSTGRES_PASSWORD_FILE: /run/secrets/pg}
    volumes: ["pg-data:/var/lib/postgresql/data"]
```
