# Settings, references and editing

Checked 2026-12-13. Both per-model tables were read in the Firefly web app, signed out, by picking every model and opening every dropdown. Settings depend on the model picked; the panel rebuilds when you switch models. Find each control by its label. Which page to use: see `web-app.md`.

`*` = default. "Standard five" = 16:9, 4:3*, 1:1, 3:4, 9:16. "GPT eleven" = Auto, 21:9, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16. "Banana fourteen" = 8:1, 4:1, 21:9, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16, 1:4, 1:8.

## Newer page: firefly.adobe.com/image-generate (main page)

Controls sit in the **Generative settings** popover. The reference count is the number on the **Add reference (N)** button. "Element" = Element is offered as a reference source.

| Model | Aspect ratios | Resolution or quality | References | Element | Other controls |
|---|---|---|---|---|---|
| Firefly Image 5 | Auto, standard five | 1K, 2K | 1 | no | |
| Firefly Image 4 | standard five (4:3*) | 2K only | 1 | no | no style panels here (use the older page) |
| GPT Image 2 | GPT eleven | Quality: Low, Medium*, High | 16 | yes | |
| GPT Image 2.5 Flare | GPT eleven + 9:21 | Quality: Low, Medium, High, Extra High, Max | 16 | yes | |
| GPT Image 2.5 Sunburst | same as 2.5 Flare | same as 2.5 Flare | 16 | yes | |
| GPT Image 2.6 Flare | same as 2.5 Flare | same as 2.5 Flare | 16 | yes | |
| GPT Image 2.6 Sunburst | same as 2.5 Flare | same as 2.5 Flare | 16 | yes | |
| Gemini Nano Banana 2.1 (picker default) | Banana fourteen (1:1*), no Auto | 1K, 2K, 4K | 14 | yes | Google Search |
| Gemini 3.1 (Nano Banana 2) | Auto + Banana fourteen | 512, 1K, 2K, 4K | 14 | yes | Google Search |
| Gemini 3.0 (Nano Banana Pro) | GPT eleven | 1K, 2K*, 4K | 14 | yes | Google Search |
| Gemini Nano Banana 3 (new) | Banana fourteen (1:1*), no Auto | 1K, 2K, 4K, **8K** | 13 | yes | Thinking level: Minimal, Medium*, High; Google Search |
| HUMAIN Image 1 | standard five (4:3*) | 2K only | **none** | no | |
| Flux 3 Image | GPT eleven + 9:21, 2:1, 7:5, 5:7, 1:2 | 768SQ, 1K*, 1.5K, 2K, 4K | 10 | yes | Google Search |
| Kling Image 4.0 | Auto*, 21:9, 16:9, 3:2, 4:3, 1:1, 3:4, 2:3, 9:16 | 2K*, 4K, **8K** | 10 | yes | Mode: Default* or Series (a thematic set); Images: 1* to 9 per run |
| MAI Image 2.7 | Auto*, 16:9, 3:2, 4:3, 5:4, 1:1, 4:5, 3:4, 2:3, 9:16 | none shown | 5 | no | Google Search |
| MAI Image 2.7 Flash | same as MAI Image 2.7 | none shown | 5 | no | Google Search |

What this page changes in practice:

- **Reference-heavy scenes:** GPT Image 2.x take 16, the Nano Banana models 13 or 14, FLUX 3 and Kling 10.
- **Print finals:** Nano Banana 3 and Kling Image 4.0 go to 8K; Nano Banana 2, 2.1, Pro and FLUX 3 to 4K.
- **A set in one run:** Kling Image 4.0's Series mode makes up to 9 related images at once. Useful for exploring a look; still check each image against the miss list.
- **GPT Image 2.5 and 2.6 Flare** have the full ratio list here (on the older page Flare had only Auto, 3:2, 1:1, 2:3).
- Ratio defaults differ by model, and some have no Auto. Set the ratio on purpose every time.

## Older page: firefly.adobe.com/generate/image

The side-panel page, still reached from the newer page's "Custom model" link.

### Adobe models

| Model | Aspect ratios | Resolution / speed | Reference images | Other controls |
|---|---|---|---|---|
| Firefly Image 5 | Auto, 16:9, 4:3, 1:1, 3:4, 9:16 | 1K, 2K | 1 ("Reference image", upload) | none |
| Firefly Image 4 Ultra | Standard five | none shown | Composition and Style references (upload or Browse gallery) | Prompt enhancement (on by default), Content type, Visual intensity, Effects, Color and tone, Lighting, Camera angle |
| Firefly Image 4 | Standard five | none shown | Composition and Style references | same as Image 4 Ultra |
| Firefly Image 3 | 16:9, 4:3*, 1:1, 3:4 (no 9:16, no Auto) | **Fast mode** toggle, on by default: lower-res quick images; "upscale later for 1 additional credit per image" | Composition and Style references | Content type, Visual intensity, Effects, Color and tone, Lighting, Camera angle |

### Partner models

| Model | Aspect ratios | Resolution or quality | Reference images | Other controls |
|---|---|---|---|---|
| Gemini 3.1 (Nano Banana 2) (picker default) | Auto*, 8:1, 4:1, 21:9, 16:9, 5:4, 4:3, 3:2, 1:1, 4:5, 3:4, 2:3, 9:16, 1:4, 1:8 | 512, 1K*, 2K, 4K | 6 | Use Google Search (off by default) |
| Gemini Nano Banana 2.1 | same 15 as Nano Banana 2 | 1K*, 2K, 4K | **14** | Use Google Search |
| Gemini 3 (Nano Banana Pro) | Auto*, 21:9, 16:9, 5:4, 4:3, 3:2, 1:1, 4:5, 3:4, 2:3, 9:16 | 1K*, 2K, **4K** | 6 | Use Google Search |
| GPT Image 2.6 Sunburst | Auto, 21:9, 16:9, 5:4, 4:3, 3:2, 1:1, 2:3, 3:4, 4:5, 9:16, 9:21 | Quality (Medium*) | 6 | |
| GPT Image 2.5 Sunburst | same 12 as 2.6 Sunburst | Quality: Low, Medium*, High | 6 | |
| GPT Image 2.6 Flare | Auto, 3:2, 1:1, 2:3 | Quality (Medium*) | 6 | |
| GPT Image 2.5 Flare | Auto*, 3:2, 1:1, 2:3 | Quality: Low, Medium*, High | 6 | |
| GPT Image 2 | Auto, 21:9, 16:9, 5:4, 4:3, 3:2, 1:1, 4:5, 3:4, 2:3, 9:16 | Quality (Medium*) | 6 | |
| GPT Image 1 | 3:2*, 1:1, 2:3 (no Auto) | none | 1 ("Subject") | |
| FLUX.2 [pro] | 21:9, 16:9, 5:4, 4:3*, 3:2, 1:1, 4:5, 3:4, 2:3, 9:16 (no Auto) | none | 4 | |
| FLUX.1 Kontext [max] | Standard five | none | 4 | |
| FLUX.1 Kontext [pro] | Standard five | none | 4 | |
| FLUX1.1 [pro] Ultra | Standard five | none | 1 | |
| FLUX1.1 [pro] Ultra Raw | Standard five | none | 1 | |
| FLUX1.1 [pro] | Standard five | none | **none** | |
| Runway Gen-4 Image | Standard five | none | **none** | |
| HUMAIN Image 1 | Standard five | none | **none** | |

What the table means in practice:

- **Wide or tall formats (older page):** only the Nano Banana 2 family offers 4:1 and 8:1 banners and 1:4 and 1:8 strips; only GPT Image 2.5 and 2.6 Sunburst offer 9:21. Most other models stop at 16:9 or 21:9.
- **Print finals (older page):** 4K exists only on Nano Banana 2, 2.1 and Pro. Everything else needs the upscaler for print.
- **GPT Image models trade resolution for Quality.** Quality changes cost (Low 5, Medium 20, High 40 to 80 credits on Adobe's page).
- **Reference tooltips:** GPT models say to name the subject in the prompt ("Add a hat to the cat"). Partner references upload from "Your device" in the signed-out view.
- FLUX 3 Image, Kling Image 4.0, MAI Image 2.7 and Nano Banana 3 are on the newer page only. FLUX.2 klein and Qwen-Image-Edit (Boards only) were on neither image page on Dec 13, 2026.

## Style panels (Firefly Image 3, 4 and 4 Ultra)

| Panel | Options seen |
|---|---|
| Content type | Photo or Art, with an Auto toggle (on) |
| Visual intensity | slider, default 8 (API range 2 to 10) |
| Composition > Reference | Add image or Browse gallery; sets structure, outline and depth |
| Styles > Reference | Add image or Browse gallery |
| Effects | tabs: All, Popular, Movements, Themes, Techniques, Effects, Materials, Concepts. Popular: Minimalism, Scandinavian, Simple, Flat design, Anime, Doodle drawing |
| Color and tone | None, Black and white, Cool tone, Golden, Monochromatic, Muted color, Pastel color, Toned image, Vibrant colors, Warm tone |
| Lighting | None, Backlighting, Dramatic light, Golden hour, Harsh light, Long-time exposure, Low lighting, Multiexposure, Studio light, Surreal lighting |
| Camera angle | None, Closeup, Knolling, Landscape photography, Macrophotography, Photographed through window, Shallow depth of field, Shot from above, Shot from below, Surface detail, Wide angle |

Effects are added as removable tags; Clear removes them all.

**Prompt enhancement** (Image 4 and 4 Ultra only): in the prompt bar, Prompt features > Prompt enhancement, on by default. Adobe's text: Firefly "will improve your prompt for you in the background after you select Generate." Turn it off when the prompt must run exactly as written.

**Number of variations:** fixed by model. Image 3 and 4 return four; Image 4 Ultra, Image 5 and most partner models return one (from earlier use; not re-checked Dec 13).

After a run: list view offers **Use settings** (same settings, new prompt) and **Generate more** (same settings and prompt). The History icon opens Files > Generation history, where every original lives.

## API sizes (Firefly Services, v3 reference)

2048x2048 (1:1, default), 2304x1792 (4:3), 1792x2304 (3:4), 2688x1536 (16:9), 1344x768 (7:4), 1152x896 (9:7), 896x1152 (7:9), 1024x1024.

## How references behave (seen in use, Dec 2026, Nano Banana Pro)

- **Say what each reference is**, in order, at the start of the prompt: "Two reference images: the first is the character sheet, the second is the same kitchen at night."
- **A reference passes on its look.** A scene used as a reference brings its brushwork with it: one streaky page made every later page that used it streaky. To borrow only the room, describe the room in words and use the clean character sheet as the style guide.
- **A reference pins its layout.** A reference with an empty plate kept the new person out of the frame. Drop scene references when the composition must change.
- **A reference image can be "only a style guide".** Saying "The reference image is only a style guide: there is NO [character] anywhere in this picture" let the character sheet set the look for a page without the character.
- **Reuse beats upload.** Once an image is in Firefly, add it again from Generation history where the picker offers it. No file chooser, no re-upload.

## Editing

| Tool | Where | Use it for |
|---|---|---|
| **Edit image / Prompt to edit** | Firefly home > Image > Edit image (help updated Sep 10, 2026) | Change or remove one thing with a sentence. Models: Firefly, Gemini 3 (Nano Banana Pro), Gemini 3.1 (Nano Banana 2), GPT Image. Reference or Subject images allowed on some models. Aspect ratio and resolution settable. |
| **Generative Fill** | Firefly web, Photoshop | Paint a mask, describe what goes there. Partner models available in Photoshop. |
| **Generative Remove** | Firefly web, Photoshop (Remove Tool 10 credits for related elements) | Take an object out cleanly. |
| **Generative Expand** | Firefly web, Photoshop | Extend the canvas to a new ratio, for example from 4:3 art to a wider spread or to add bleed. |
| **Upscale** | Firefly web, Boards (Topaz), Photoshop, API | Raise pixel size for print. 10 credits up to 25 MP. |

**The matching-pair trick:** generate the fuller image (character on the plate), then Edit image > prompt "Remove the [character] from the plate. Leave the plate empty except for a few small crumbs where it was. Change nothing else." The result keeps the same room, light and framing. Two separate generations rarely match this closely.

## Print math

- Pixels needed = (trim + bleed on each side) x 300 DPI. Example: 11 x 8.5 in landscape with 0.125 in bleed = 11.25 x 8.75 in = 3375 x 2625 px.
- A 2K landscape 4:3 image is about 2300 x 1700 px on the API's size table (2304x1792): short of that, so plan to upscale by about 1.5x, or generate at 4K on a Nano Banana model.
- Match the generation ratio to the trim ratio, or plan the crop or Generative Expand before final runs. 11 x 8.5 is about 1.29:1, closest to 4:3 (1.33). Check the table: GPT Image Flare models and GPT Image 1 have no 4:3.
- Keep text-safe space in the composition ("upper third a calm, plain wall... space for a title") and set real type in layout software. AI lettering is never print-ready.
