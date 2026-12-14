---
name: adobe-firefly
description: >-
  Make images with Adobe Firefly and keep a character, place and style the same
  across a set (picture books, comics, storyboards, product series). Covers the
  ways in (Firefly web app in a browser, Firefly Services API, Adobe's MCP and
  connector options), both image pages and their model pickers (Firefly Image
  3/4/5, Nano Banana 2, 2.1, Pro and 3, GPT Image 1/2/2.5/2.6, FLUX, Kling, MAI,
  Runway, HUMAIN), each model's aspect ratios, resolutions, quality levels and
  reference limits, Elements (saved characters, places and objects), generative
  credits, style references, Edit with prompt, fill, upscaling, print planning
  and safe browser steps. Use when the user wants to generate, edit or upscale
  images in Firefly, pick a model or setting, estimate credits, write Firefly
  prompts, use reference images or Elements, build a character sheet, or keep
  illustrations consistent from page to page, even if they only say "make the
  art for my book" and Firefly is their tool.
compatibility: >-
  Any agent. Generating images needs a Firefly or Creative Cloud plan and either a browser
  tool the user signs in to, Firefly Services API credentials, or Adobe's Run-Workflow MCP.
  Without those, the skill still plans prompts, settings and series for the user to run.
metadata:
  version: "0.3.0"
  facts-checked: "2026-12-13"
---

# Adobe Firefly

Firefly is Adobe's image and video generator. Since 2025 it is also a front end for other companies' models (Google's Gemini "Nano Banana" models, OpenAI's GPT Image, Black Forest Labs' FLUX, Kling, Microsoft's MAI, Runway, HUMAIN), billed in Adobe **generative credits**. The web app has two image pages: the newer **firefly.adobe.com/image-generate** (the main one) and the older **/generate/image** (custom models and style panels). Their model lists and limits differ. This skill has two jobs:

1. **Know the tool**: which way in works for the agent, which model to pick, what it costs, which settings each model has.
2. **Run a consistent series**: get the same character, room and paint style across many images without burning credits or the user's patience.

Model lists, credit prices and promotions change every few weeks. Every fact in `references/` carries the date it was checked. **Before quoting a price or promising a setting, look at the model picker or Adobe's partner-models page**; treat the tables as a starting map, not the truth.

## Reference files

| Need | File |
|---|---|
| Ways in: web app in a browser, Firefly Services API, MCP servers, Adobe's "Adobe for creativity" connector, Photoshop and Boards | `references/connections.md` |
| **Driving the web app**: the two image pages, the Generative settings popover, the right Generate button, one image per step, Elements, downloads | `references/web-app.md` |
| Both model pickers, what each model is good at, credits per image, promotions | `references/models-and-credits.md` |
| **Per-model settings tables for both pages** (aspect ratios, resolution, quality, reference limits, toggles), style panels, effects, Edit with prompt, fill, remove, expand, upscale, print math | `references/settings-and-references.md` |
| The consistent-series method: character sheet, scene prompts, matching pages, miss checklist, print planning | `references/consistent-series.md` |
| Prompt patterns and wording that worked or failed | `references/prompt-patterns.md` |
| Where each fact came from, with dates | `references/sources.md` |

## Pick the way in first

| Situation | Way in | Notes |
|---|---|---|
| A person with a Firefly or Creative Cloud plan, any model | **Firefly web app** (firefly.adobe.com), driven in the user's signed-in browser or by the user | The only route to every partner model and every setting. Agents drive it with browser tools. |
| A company with Firefly Services (API) credentials | **Firefly Services API** (`firefly-api.adobe.io`) | Adobe's own Firefly models, sizes, style and structure references, fill, expand, upscale. Partner models aren't documented on the API. |
| A company with Firefly Creative Production | **Run-Workflow MCP** (Adobe hosted, works in Claude Code, Claude Desktop, Cursor) | Runs saved Firefly workflows, including generating or modifying images. |
| An agent with Adobe's "Adobe for creativity" connector (offered in Claude) | Editing, resizing, Express templates, photo batches | **Cannot generate new Firefly images** (Adobe community manager, Aug 31, 2026). Good for the after-steps. |
| Generative Fill inside a layered file | Photoshop | Partner models are available in Generative Fill. |

Details, auth and gotchas: `references/connections.md`.

## Pick the model

Start here, then confirm in the picker (names and prices move). Limits below are from the newer image page, read model by model on Dec 13, 2026; the older page's limits are lower for several models (`references/settings-and-references.md`).

- **Consistent illustrated series with a reference character:** Gemini 3.0 (Nano Banana Pro). Best at following long prompts, keeping a character from a reference and honoring "don't" lists (seen in use). 14 references; 1K, 2K or 4K. 40 credits per image (Adobe's page, Dec 2026); check the cost before generating. Save the character as an **Element** and use it on every page.
- **Newest Google model, biggest finals:** Gemini Nano Banana 3 (newer page only): 13 references, up to **8K**, a Thinking level setting. Not yet tried on a series here and not yet priced on Adobe's page; test it against Nano Banana Pro on one page first.
- **The most references at once (cast plus room plus props):** GPT Image 2, 2.5 and 2.6 take **16** on the newer page; the Nano Banana models 13 or 14.
- **Cheap or free exploration:** Gemini 3.1 (Nano Banana 2) or Firefly Image 5. Nano Banana 2 adds a **512** draft size and the widest ratio list (8:1 banners to 1:8 strips). Often unlimited during promotions; check the badge in the picker. Weaker at fine detail and counts.
- **A quick set of variations:** Kling Image 4.0's Series mode makes up to 9 related images in one run (2K to 8K, 10 references). Good for exploring a look, not for final pages.
- **Commercially safe stock-style output:** Adobe's own Firefly Image models (trained on licensed content, per Adobe). For the style panels (composition and style references, effects, color, lighting, camera angle) use Image 3, 4 or 4 Ultra on the older page. Partner model output has different terms; tell the user when that matters.
- **Typography or poster lettering:** GPT Image or FLUX are usually stronger. GPT Image models have **Quality** (up to Max on 2.5 and 2.6) instead of resolution. Set real type in layout software for anything that will be printed.
- **Text only, no references possible:** HUMAIN Image 1 (both pages), and on the older page FLUX1.1 [pro] and Runway Gen-4 Image. Don't pick them for a series.
- **Upscale for print:** Firefly Upscaler or Topaz Gigapixel inside Firefly (10 credits up to 25 MP).

Full tables: `references/models-and-credits.md` (cost) and `references/settings-and-references.md` (settings).

## Rules that save the most credits and patience

1. **Lock one character sheet and reuse it.** Make the sheet once (front, three-quarter, three expressions on a plain background). Every later image uses it as a reference image.
2. **Reuse references already in Firefly instead of uploading again.** Save the hero (and recurring places or props) as **Elements** and add them with `@name` or Add reference > Element, on models that offer Element. Otherwise add images from Generation history or Adobe cloud storage. Uploading from the device on every image opens a file chooser (and in agent setups a permission prompt) each time; users hate it. Never delete an Element unless the user asks.
3. **Never write the thing you don't want.** Naming an object, even as "no X", tends to put it in the picture. Describe what you want so precisely that the unwanted thing has no room.
4. **Lead with whatever is new.** When a new character enters a scene, the prompt opens with that character and the earlier scene is dropped from the references, or the model copies the old layout and leaves the newcomer out.
5. **To make two images match, edit one; don't generate twice.** For a before/after pair, make the fuller image, then use Edit with prompt to remove the element ("Remove the [thing]. Change nothing else."). Two separate generations rarely line up.
6. **Check every result before moving on** against the miss list in `references/consistent-series.md`: missing faces, extra or missing limbs, wrong counts, hands passing through glass, floating objects, unwanted lettering, style drift.
7. **Plan the print size before final art.** Choose trim size and aspect ratio first, and confirm the model offers that ratio (lists differ a lot; see the settings table). Generate finals at the highest resolution the model offers in that ratio, then upscale to 300 DPI at trim plus bleed. Screenshots of results are review copies only; download originals from Generation history.
8. **Turn off Prompt enhancement when wording matters.** On the older page, Firefly Image 4 and 4 Ultra rewrite short prompts in the background by default (Prompt features > Prompt enhancement). Switch it off for series work so the exact prompt is what runs.
9. **Keep a prompt log.** For each image: model, ratio, resolution or quality, references, full prompt, what worked, what missed, credits. The log becomes the style guide for the next page.

## Workflow for a series

1. **Brief.** Get the cast, the look (one or two artist references plus a medium, such as "warm textured gouache"), the trim size and the credit budget. Write standing rules as they come up (for example, "every character has a face").
2. **Character sheet.** Iterate on a free or cheap model until the design is right, then make the keeper on the model you'll use for scenes. Save its history entry.
3. **Anchor scenes.** Make one or two key scenes with the sheet as reference. These become references for the room and palette.
4. **Page by page.** Shared opening sentence (style + "use the same character from the reference image"), then the scene, then the expression in exact terms (eyes, mouth, brows), then the "no" list in positive form. One generation at a time; review before the next.
5. **Review rounds.** Show the user pages side by side, collect notes, turn repeated notes into standing rules, redo only the pages that miss.
6. **Finals.** Re-run the picks at final ratio and resolution, upscale, download originals, assemble.

Full method, templates and the miss checklist: `references/consistent-series.md`.

## Working through a browser

When the agent drives firefly.adobe.com (full steps: `references/web-app.md`):

- Use the user's own signed-in browser. Never ask for or type their Adobe password.
- Settings and reference limits can be checked signed out on both pages. Credit costs and generating need a sign-in.
- Before each generation check four things: the **model** (Firefly remembers the last one used), **Image** not Video on the Generation type switch, the **settings** in the Generative settings popover (it rebuilds per model), and the **ratio** after attaching references (some attachments reset it to Auto).
- Press the prompt bar's own **Generate**. Every result card has a **Generate video** button; clicking it switches to video and spends video credits.
- Read the credit cost before the first paid run of a session and keep a running total. If a cost dialog appears, never press Continue on a cost the user hasn't agreed to.
- One generation per step. If a tool call times out, look at the results feed before pressing Generate again, or you pay twice. The feed keeps only a few cards loaded; find the new one by its prompt text.
- Find controls by their label, not their position; Firefly's layout changes often and sometimes has hidden duplicate controls.
- Download originals (card download button, or several at once as a zip). A screen capture is not the original.
- If a sign-in, site check, paywall or policy message stops the agent, hand that step to the user with the exact message; don't work around it.

## What this skill does not cover

- Video generation in depth (Firefly video models are listed in `models-and-credits.md` for reference only).
- Licensing or legal advice on commercial use of partner-model output: point the user to Adobe's terms.
- Layout and typesetting of the finished book (use page-layout tools; set real type rather than AI lettering).
