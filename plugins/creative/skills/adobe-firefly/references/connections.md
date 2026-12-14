# Ways into Firefly

Checked 2026-12-13. "Verified" = read on an Adobe page or seen in use on that date. "Inferred" = reasoned from what was read; confirm before relying on it.

## 1. Firefly web app (firefly.adobe.com)

The fullest route: every Adobe and partner model, every setting, Generation history, Elements, Boards. It has two image pages (the newer firefly.adobe.com/image-generate is the main one; the older /generate/image keeps custom models and style panels). How to drive them step by step: `web-app.md`.

- **Who:** anyone with an Adobe account; paid Firefly or Creative Cloud Pro plans get monthly generative credits (Firefly Standard 2,000, Pro 4,000, Pro Plus 10,000; Adobe community post, Nov 30, 2026). *Verified.*
- **Standard features** (Text to Image on Adobe models, Generative Fill, Generative Expand and others) are unlimited on paid Firefly plans; **premium features** (partner models, video, audio) spend credits. *Verified (same post).*
- **Agent access:** there is no public consumer API for the web app. An agent drives it through a browser: the user's own signed-in browser (for example a browser extension such as Claude in Chrome, or the host's own browser tool) or a cloud browser the user signs in to. *Verified in use, Dec 2026.*
- **Signed out:** both image pages and their settings (model picker, every dropdown, reference menus) work without a sign-in, so an agent can check settings without the user. Credit costs and generating need a sign-in. *Verified Dec 13, 2026.*
- **Gotchas seen in use (Dec 2026):**
  - Uploading a reference from the device opens a file chooser every time. After the first upload the image sits in Generation history; add it from there where the reference picker offers it (it did for Nano Banana Pro when signed in; the signed-out picker shows only "Your device").
  - Saved screenshots of results are ~500 to 1,300 px wide. Originals (512 to 4K, by model) must be downloaded from the result viewer or Files > Generation history.
  - Cloud browsers can be blocked by Adobe's sign-in checks; the user's own browser is more reliable.
  - The prompt box on some models has a character limit (Firefly Image 5: 1,024 characters, matching the API's documented limit). Long series prompts need a model without that limit, such as Nano Banana Pro.
  - The settings panel rebuilds when the model changes; a dropdown below the fold may only scroll into view on the first click and open on the second.

## 2. Firefly Services API (developer.adobe.com/firefly-services)

For companies with Firefly Services credentials. *Who can get credentials is not stated on the pages read; Firefly Services is sold to enterprise customers (inferred).*

- **Auth (verified):** client-credentials token from `https://ims-na1.adobelogin.com/ims/token/v3`, scopes `openid,AdobeID,session,additional_info,read_organizations,firefly_api,ff_apis`. Tokens last 24 hours.
- **Upload (verified):** `POST https://firefly-api.adobe.io/v2/storage/image` with a PNG, JPEG or WebP returns an upload ID. Presigned URLs from S3, SharePoint or Dropbox can be used instead.
- **Generate (verified):** `/v3/images/generate`. The synchronous v3 endpoints were **removed Oct 3, 2025**; use the async versions (the `-async` job endpoints) and poll the job. Confirm exact paths in the current API reference.
- **Request fields (verified, v3 reference):** `prompt` (1 to 1,024 chars), `negativePrompt` (up to 1,024), `contentClass` (`photo` or `art`), `visualIntensity` (2 to 10), `numVariations` (1 to 4), `seeds` (1 to 4 unique ints), `tileable`, `promptBiasingLocaleCode`, `size`, `style.imageReference.source.uploadId`, `structure.imageReference.source.uploadId`.
- **Sizes (verified, v3 reference):** 2048x2048 (1:1, default), 2304x1792 (4:3), 1792x2304 (3:4), 2688x1536 (16:9), 1344x768 (7:4), 1152x896 (9:7), 896x1152 (7:9), 1024x1024.
- **Image 5 / custom models (verified, migration guide):** a new, incompatible request schema. `aspectRatio` and `modelVersion` removed (size only; model chosen in a header), `N` renamed `numVariations`, `modelId` replaced by `customModelId`, new `upsamplerType` and `visualIntensity`. The guide is internally inconsistent about `modelSpecificPayload`; check the reference.
- **Other endpoints (verified, changelog):** Generate Similar, Expand, Fill, Object Composite, Generate Video (Jun 2025), Composite Operations (Mar 2026), Upscale (GA Apr 24, 2026; `precise_upsampler_v1` is the default, `creative_upsampler_v1` now returns 422).
- **Partner models on the API:** not mentioned in the changelog or references read. *Assume Adobe models only until Adobe documents otherwise.*

## 3. Adobe MCP and connector options

| Option | Generates new images? | Who | Status |
|---|---|---|---|
| **Adobe for creativity** (Adobe's Claude connector) | **No.** Edits, resizes, batch photo edits, Express templates, PDFs, Quick Cut video. | Anyone with the connector in Claude | Adobe community manager confirmed no Firefly generation on Aug 31, 2026; users have filed a feature request. *Verified.* |
| **Run-Workflow MCP** (Adobe hosted) | Yes, through Firefly Creative Production workflows ("generate or modify image content", remove backgrounds, composite into templates, video) | Enterprise Firefly Creative Production customers (Adobe's own `run-workflow` skill says it needs that entitlement) | Help page updated Jul 28, 2026; clients: Claude Code, Claude Desktop, Cursor. Models not named. *Verified.* |
| **firefly-services-mcp** (FocusGTS, open source, npm `@focusgts/firefly-services-mcp`) | Yes, via the Firefly Services API (generate, similar, expand, fill, composite, video, upload) plus Photoshop and Lightroom APIs | Needs your own Firefly Services API credentials | Early (v0.1 to v0.2); its own docs disagree on tool count. *Verified Oct 2026 copy.* |
| **Vinkius "Adobe Firefly MCP"** (hosted third party) | Yes (text_to_image, generative_fill, expand, similar, vector, text effects) | Vinkius token plus an Adobe developer account | Third-party host; Adobe isn't named as operator. Weigh sending credentials and images through it. *Verified page, date unknown.* |

Agent-skill libraries (skills.sh, tessl, claudskills) list a few Adobe items: Adobe's own `adobe/skills` repo (AEM, analytics, App Builder, the Adobe for creativity skills, and `run-workflow`); an "Adobe Firefly API batch image generator" skill that only wraps the API's text-to-image and fill endpoints with no model, size or reference detail; and generic "Adobe" company skills. None found (Dec 13, 2026) covers the web app, partner models, credits or a consistent-character method.

## 4. Inside other Adobe apps

- **Photoshop:** Generative Fill can use partner models such as Nano Banana Pro (Adobe blog, Nov 20, 2025). Good for fixing one region of a finished page while keeping layers.
- **Firefly Boards:** moodboard canvas with the same models, plus Qwen-Image-Edit (Boards only) and Topaz Bloom upscaling. Useful for laying out a whole book's pages side by side.
- **Firefly mobile:** has Prompt to edit; fine for quick fixes, not for running a series.

## Choosing

- An individual author or designer: web app in their own browser. Nothing else reaches partner models today.
- A company pipeline on Adobe models only: Firefly Services API (direct or through an MCP wrapper).
- A company with Creative Production: Run-Workflow MCP.
- Post-production (resize, retouch, layout to PDF): Adobe for creativity connector.
