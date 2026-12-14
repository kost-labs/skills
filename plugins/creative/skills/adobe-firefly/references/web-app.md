# Driving the Firefly web app

Checked 2026-12-13 on both image pages, signed out. Several tips below were first written up in rgexponential/firefly-studio-skills (MIT licence, Copyright (c) 2026 Firefly Studio Skills Contributors) and are restated here in our own words; the ones marked *seen* were also observed directly on Dec 13. Firefly's layout changes often, so treat every control name as something to confirm on the page.

## Two image pages

| Page | What it is | Use it for |
|---|---|---|
| **firefly.adobe.com/image-generate** ("Generations") | The current main page. One prompt bar, an Image/Video switch, a **Generative settings** popover, an **Add reference** menu and a results feed. 16 image models. | Almost everything: the newest models (Nano Banana 3, FLUX 3, Kling Image 4.0, MAI Image 2.7), the highest reference limits, Elements. *Seen.* |
| **firefly.adobe.com/generate/image** | The older Generate image page with a side panel. 21 image models. The newer page's "Custom model" link goes here. | Custom models; the style panels (Composition, Style, Effects, Color and tone, Lighting, Camera angle) on Firefly Image 3, 4 and 4 Ultra; models only it lists (Firefly Image 3, 4 Ultra, GPT Image 1, FLUX.2 [pro], the Kontext and FLUX1.1 models, Runway). *Seen.* |

The two pages give the same model different limits (for example GPT Image 2 takes 16 references on the newer page and 6 on the older one). Read the limits on the page you're using.

## Before every generation

1. **Model.** Firefly remembers the last model used, so the picker may not show the one you expect. Open **Generative settings** and check the Model line. *Seen: the popover shows the current model.*
2. **Image or Video.** The prompt bar has an Image/Video switch (labelled Generation type). Check it says Image. *Seen.*
3. **Settings.** The Generative settings popover holds Model, then only the controls that model has: Aspect ratio, Resolution or Quality, Mode (Default or Series), Images (count), Thinking level, Google Search. It rebuilds when the model changes, so read it again after each switch. *Seen.*
4. **Close the popover.** Click the Generative settings button again or click outside it. Escape may close only an inner dropdown. Check the popover is gone before typing the prompt.
5. **References.** The **Add reference (N)** button shows how many references the model takes. Sources: Your device, Adobe cloud storage, Adobe Stock, and Element on models that support Elements. *Seen.* Attaching a reference may switch the ratio to Auto on some models; check the ratio after attaching.
6. **Credits.** Signed in, the cost shows near Generate. Some partner models also show a cost dialog with a Continue button. Read the number, compare it with the user's budget and say it before the first paid run of a session. Never press Continue on a cost the user hasn't agreed to.

## Pressing the right Generate

- Each finished result card has its own **Generate video** button. Clicking that by mistake switches the page to video and spends video credits. Target the prompt bar's own **Generate** button (exact name; one build used the test id `ugi-generate-button`), never the first element whose text contains "Generate".
- Generate is disabled until there's a prompt (tooltip "Add a prompt to generate"). *Seen.*
- **Clear all** next to Generate empties the prompt and references but keeps the model. *Seen: the button is there; keeping the model is from the reference repo.*

## One image per step

- Run one generation, wait for it, check it, then decide on the next. Tool calls that wait too long (about a minute) can time out while the image is still being made. After a timeout, look at the feed before pressing Generate again, or you pay twice.
- The results feed only keeps about three cards in the page at once and loads others as you scroll. To find the new result, look for an image that wasn't there before whose description starts with the opening words of your prompt, and wait until it has finished loading.
- The floating prompt bar covers the lower part of the feed. Scroll a card toward the top before clicking it.
- Firefly sometimes has hidden copies of a control. Click the visible one.

## Elements (saved characters, places and objects)

Elements are Firefly's saved references with a name and a type, kept in the account.

- **Find them:** the left assets panel has an Elements tab. Search, filter (All, Character, Location, Object, Samples) and sort.
- **Make one:** Create, then pick images from Generation history or upload them, give a name and a type, and wait until the card shows it is ready.
- **Use one:** type `@` in the prompt and pick it, or choose Add reference > Element. Check it appears as a mention chip in the prompt.
- **Which models:** only models that support Elements list Element as a reference source. On Dec 13 that was GPT Image 2, 2.5 and 2.6, the Nano Banana models, FLUX 3 and Kling Image 4.0; not Firefly Image 4 or 5, HUMAIN or MAI. *Seen (the Element source appeared or not per model).* If Elements are missing, switch to a model that supports them.
- **Card menu:** "..." has Use, Edit and Delete. Never delete an Element unless the user asks.
- Signed out, the Elements tab and card steps couldn't be checked. Confirm the exact labels signed in.

## Results and downloads

- Show details on a result lists its prompt, model and resolution. Use it to fill the prompt log.
- Download from the card's download button, or select several and download them together (they come as one zip). A screenshot is not the original.

## When to stop and hand back

- Sign-in, a site check, a paywall, a content-policy message or an upgrade prompt: stop, tell the user the exact message, and let them act. Never type their password.
- A cost that is higher than expected: stop and ask.
