# Plugins & Scripting

## Contents
- [Choosing Lua vs Python vs external service](#choosing-lua-vs-python-vs-external-service)
- [Lua scripting](#lua-scripting)
- [Python plugin](#python-plugin)
- [Official plugin ecosystem](#official-plugin-ecosystem)
- [DICOMweb plugin](#dicomweb-plugin)
- [Viewers](#viewers)

## Choosing Lua vs Python vs external service

| Mechanism | Best for | Limits |
|---|---|---|
| **Lua** (`LuaScripts`) | Small synchronous policies: routing rules, accept/reject filters, tag-based decisions | Blocking (keep callbacks fast), limited libraries, awkward for HTTP calls out |
| **Python plugin** | Real logic in-process: REST endpoint extensions, event handlers, custom services | Runs inside Orthanc's process — a crash or GIL-bound loop hurts the server |
| **External service on /changes** | Heavy processing (image math, ML inference), independent scaling/deploys | Polling latency; you manage the service |

Rule of thumb: route/filter in Lua or Python; *process* in an external worker. Never do minutes of compute inside a callback.

## Lua scripting

Loaded via `"LuaScripts": ["/etc/orthanc/rules.lua"]`. Key callbacks:

```lua
function OnStoredInstance(instanceId, tags, metadata, origin)
  -- e.g. auto-forward everything from a given modality
  if tags['Modality'] == 'MR' then
    SendToModality(instanceId, 'pacs')          -- or SendToPeer(instanceId, 'peer')
  end
end

function OnStableStudy(studyId, tags, metadata)
  -- whole-study trigger (fires after StableAge seconds of quiet)
end

function ReceivedInstanceFilter(dicom, origin, info)
  -- return false to reject an inbound instance (e.g. wrong SOP class)
  return dicom.SOPClassUID ~= '1.2.840.10008.5.1.4.1.1.7' -- reject Secondary Capture
end

function IncomingHttpRequestFilter(method, uri, ip, username, httpHeaders)
  return true                                    -- coarse HTTP authz hook
end
```

Also available: `OnStoredInstance` origin inspection (DIMSE vs REST vs Lua), `RestApiPost('/modalities/pacs/store', instanceId)` to call Orthanc's own REST from Lua, `ModifyInstance` on the fly. Keep Lua deterministic and fast; log decisions (`print()` goes to Orthanc's log).

## Python plugin

Config: load the plugin `.so`/image (`orthancteam/orthanc` bundles it; `jodogne/orthanc-python` for upstream) + `"Python": {"Path": "/etc/orthanc/app.py"}` (key name varies by packaging — check the startup log). Capabilities: everything Lua does, plus custom REST routes, scheduled work, full PyPI ecosystem (install into the image).

```python
import orthanc, json

def on_change(change_type, level, resource_id):
    if change_type == orthanc.ChangeType.STABLE_STUDY:
        study = json.loads(orthanc.RestApiGet(f'/studies/{resource_id}'))
        # tag it, forward it, or enqueue external processing
        orthanc.RestApiPut(f'/studies/{resource_id}/metadata/4001', 'seen')

def report(output, uri, **request):
    output.AnswerBuffer(json.dumps({'ok': True}), 'application/json')

orthanc.RegisterOnChangeCallback(on_change)
orthanc.RegisterRestCallback('/my-app/report', report)     # served under Orthanc's HTTP
```

`orthanc.RestApi*` calls loop back into the server without auth/network overhead. For CPU-heavy work, hand off to a queue/thread and return — change callbacks run on server threads.

## Official plugin ecosystem

| Plugin | Purpose |
|---|---|
| **DICOMweb** | QIDO/WADO/STOW-RS server + client to remote DICOMweb servers |
| **PostgreSQL / MySQL / ODBC** | Index (and optional storage) in a real DB |
| **Object storage** (S3, Azure, GCS — orthancteam) | Attachments in buckets |
| **Python** | In-process scripting (above) |
| **Authorization** | External per-request authorization / token validation (pairs with orthanc-auth-service) |
| **Orthanc Explorer 2 (OE2)** | Modern UI (default in orthancteam images) |
| **Stone Web Viewer** | Diagnostic-oriented web viewer plugin |
| **OHIF plugin** | Serve OHIF viewer off Orthanc's DICOMweb |
| **WSI** | Whole-slide imaging pyramid serving |
| **Transfers accelerator** | Fast bulk Orthanc↔Orthanc transfers |
| **Multitenant DICOM** | Multiple AETs → label-partitioned content |
| **Housekeeper** | Background re-processing after config changes |
| **GDCM** | Decoding for exotic transfer syntaxes |

Labels (built-in since 1.12): tag resources (`PUT /studies/{id}/labels/research`) and filter by label — the lightweight multi-tenancy / cohort tool.

## DICOMweb plugin

```jsonc
"DicomWeb": {
  "Enable": true,
  "Root": "/dicom-web/",
  "EnableWado": true, "WadoRoot": "/wado",     // legacy WADO-URI too
  "Ssl": false,
  "StudiesMetadata": "MainDicomTags",           // or "Full"/"Extrapolate" — response completeness vs speed
  "Servers": {                                  // act as DICOMweb *client* to remotes
    "cloudpacs": {"Url": "https://pacs.example/dicom-web/", "Username": "u", "Password": "p"}
  }
}
```

Serves QIDO (`/dicom-web/studies?...`), WADO-RS (`/dicom-web/studies/{uid}/...`), STOW (`POST /dicom-web/studies`). Client side: `POST /dicom-web/servers/cloudpacs/stow`, `/retrieve`, `/qido` — Orthanc as a DIMSE↔DICOMweb bridge in either direction, which is its killer integration trick: legacy scanner speaks C-STORE to Orthanc, cloud consumes DICOMweb from it.

## Viewers

- **OE2**: admin/browse UI, not diagnostic.
- **Stone Web Viewer**: plugin, decent general viewing, MPR.
- **OHIF**: richest open viewer (measurements, SR display, SEG overlay); point it at Orthanc's DICOMweb — either via the OHIF plugin or a standalone OHIF deployment configured with the `/dicom-web` data source. Standard demo/eval stack: Orthanc + PG + OHIF in compose.
