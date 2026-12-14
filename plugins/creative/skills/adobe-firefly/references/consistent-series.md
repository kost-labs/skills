# Consistent series method

Learned making a 32-page picture book in Firefly with Nano Banana Pro (Dec 2026): one cookie hero, six other treats with faces, a kind adult, one kitchen across day and night, about 25 paid generations including two review rounds. The method holds for any set of images that must look like one artist made them.

## 1. Before any art

- **Cast list** with one line each: shape, colors, features that identify them, personality. Note gender cues where they matter ("clearly a girl: long dark curled eyelashes, thin softly arched eyebrows, rosy cheeks").
- **Style line** reused word for word on every prompt: medium + artist touchstones + finish. Example: "Children's picture book illustration in warm textured gouache, like Oliver Jeffers meets Pixar concept art, soft visible brushstrokes."
- **Trim size and ratio.** Decide before finals (see `settings-and-references.md`, Print math) and check the scene model offers that ratio (lists differ by model; GPT Image Flare models, for example, have no 4:3). Drafts can use a stand-in ratio.
- **Model and reference budget.** Count the references a typical page needs (sheet, room, second character). On the newer image page GPT Image 2.x take 16, the Nano Banana models 13 or 14, FLUX 3 and Kling 10, MAI 5, Firefly Image 4 and 5 only 1; on the older page most partner models take 6 and FLUX Kontext 4. HUMAIN, FLUX1.1 [pro] and Runway take none and can't hold a character. Full tables: `settings-and-references.md`.
- **Standing rules file.** Start empty. Every time the user gives the same note twice, it becomes a rule that is checked on every page.
- **Budget.** Credits per image times pages times about 1.5.

## 2. The character sheet

One image, plain warm background, the hero drawn five times: front, three-quarter, and three expressions (for example hopeful, worried, content). "Same color, same features and same proportions in every drawing. Clean turnaround sheet, no lettering."

- Iterate on a free or cheap model to settle the design, then make the keeper on the scene model. In use, the same prompt on Nano Banana Pro followed feature wording far better than on Nano Banana 2 or Firefly Image 5.
- Zoom out to thumbnail size and check the hero still reads as what it is.
- Models ignore exact counts of small features (raisins, spots, buttons). Ask for "a few ... spaced far apart, mostly bare ..." and accept close enough.
- Posture words can add body parts: "tilted forward" grew legs on a cookie. "Resting flat on the table like a real cookie" and "No arms, no legs" fixed it.
- Expect the sheet to add labels sometimes even with "no lettering"; crop or regenerate.

## 3. Scene prompts

Order matters. A pattern that worked:

1. Style line.
2. What each reference is ("The reference image is the character sheet: use the same character, same face, same ...").
3. The **new or main subject first**. If a person enters for the first time, open with them: "The main subject is a PERSON: a kind, friendly adult early-morning janitor in a simple blue work shirt, shown from the chest up..."
4. Setting, with fixed anchors repeated every time: "same kitchen, same table, same window at the upper left, same large white oval ceramic plate with a slightly raised edge, camera at the table's edge slightly above the plate".
5. Expression in exact physical terms: eyes (direction, open or closed), mouth (shape), brows. Say "NOT smiling" outright when the mood is quiet; models default to smiling.
6. Light and palette ("deep peaceful blues and purples, never harsh black; the cookie's warm tan-brown is the only warm color").
7. Positive "no" list: "No arms, no legs, no lettering." Plus the rule lines for the page.

Crowd scenes need hard numbers and a face rule: "EXACTLY FIVE treats... EXACTLY THREE hands... only ONE sugar cookie. EVERY treat has its own clearly visible face with eyes and a mouth, no blank treats."

On Firefly Image 4 or 4 Ultra, turn Prompt enhancement off first so these words run as written.

## 4. Picking references per page

| Page type | References |
|---|---|
| Hero alone, new setting | character sheet only |
| Same room as an earlier page | character sheet + that page (say which is which) |
| New character enters | character sheet only; describe the room in words |
| Same new character again | character sheet + the page that introduced them |
| No hero in frame | character sheet as "only a style guide", room in words |
| Before/after pair | generate the full one, then Edit image to remove (see `settings-and-references.md`) |

**Use Elements where the model supports them.** Once the character sheet is settled, save the hero (and any recurring place or prop) as an Element with a clear name, then add it to each page with `@name` or Add reference > Element. It saves uploading the sheet every time and is built for keeping a character across images (not yet tested on a full series here; compare against the sheet on the first few pages). Steps and supported models: `web-app.md`. Where Elements aren't offered, add references from Generation history where the picker offers it, rather than uploading each time.

## 5. Miss checklist (run on every result)

- [ ] Every character that should have a face has eyes and a mouth, including background and departing ones.
- [ ] No extra arms or legs; no extra copies of a character; counts of hands and characters match the prompt.
- [ ] Characters sit on surfaces, not floating beside them; no motion lines unless asked.
- [ ] Physics: hands never pass through glass, lids or walls (lift the lid aside first, in the prompt).
- [ ] The hero reads as itself at thumbnail size (small dark features can read as something else).
- [ ] Expression matches the beat (eyes, mouth, brows).
- [ ] Setting anchors match neighboring pages: window side, plate shape, table color, camera height.
- [ ] Style drift: streaky or swirly brushwork, smoother "cartoon" finish, realism creeping in. Compare side by side with the anchor page.
- [ ] No lettering, labels or watermarks.
- [ ] Gender and identity cues held where the cast list sets them.

Note each miss in the prompt log with the fix wording that solved it.

## 6. Review rounds with the user

- Show pages side by side or in a draft PDF at the real trim, with text placed, not one at a time.
- Ask for notes in one pass; group them into standing rules; redo only the pages that miss.
- One generation per redo, then check, then the next. Batch-generating ten redos wastes credits when the first one reveals a wording fix.
- Keep earlier versions (`_v1`, `_v2`, `_try1_reason`) so the user can compare.

## 7. Finals

1. Lock trim size and ratio.
2. Re-run each pick at the highest resolution in that ratio (same prompt, same references). 4K is offered on the Nano Banana models; others top out lower.
3. Upscale to trim-plus-bleed at 300 DPI.
4. Download originals from Generation history, not screenshots.
5. Set the title and text as real type in layout software; keep a calm text-safe area in cover art.

## 8. Prompt log template

```
## Page N: <beat> (<date>)
Model: <model>, <ratio>, <resolution or quality>, <credits>
References: <which, from history or upload>
Prompt: <full text>
Result file: <name>
Worked: <...>
Missed: <...>
Fix for next time: <wording>
Running credits: <total>
```
