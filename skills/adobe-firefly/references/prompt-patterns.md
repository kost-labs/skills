# Prompt patterns

From Firefly use on Nano Banana Pro, Nano Banana 2, Firefly Image 5 and (for comparison) another web generator, Dec 2026. Patterns, not guarantees: re-test when a model updates. On Firefly Image 4 and 4 Ultra, turn off Prompt enhancement before testing wording, or Firefly rewrites the prompt in the background.

## Wording that worked

| Goal | Wording |
|---|---|
| Hold a character from a reference | "Use the [character] from the reference image as the same character: same face, same [feature], same [feature]." |
| Two references | "Two reference images: the first is the character sheet, the second is the same kitchen at night." |
| Keep a character alive in a crowd | "the [character] ... is a living character and KEEPS ITS FACE" |
| Make every background character have a face | "EVERY treat has its own clearly visible face with eyes and a mouth, no blank treats." |
| Exact counts | Capitals and words: "EXACTLY FIVE treats ... EXACTLY THREE hands ... only ONE sugar cookie" |
| Stop floating | "rest flat ON the plate, inside its rim, nothing in the air, no motion lines" |
| Stop limbs on objects | "No arms, no legs." / "resting flat on the table like a real cookie" |
| Quiet, non-smiling mood | "NOT smiling, mouth a small soft flat line, eyes turned up and to the side, gazing toward the window" |
| Surprise | "eyes wide open ... eyebrows lifted high, mouth a small open 'oh'" |
| Clear a lid before a hand | "the dome is already lifted off and set down BESIDE the plate ... hand in open air" |
| Unmistakable female cue on a non-human | "clearly a girl: long dark curled eyelashes, thin softly arched eyebrows, rosy cheeks" |
| Calm finish | "Soft, clean, even paint surfaces on the plate and table: no swirls, no streaks, no harsh sharpening, no heavy texture." |
| One painting, not a split panel | "one single continuous painting with no split, no panel, no border" |
| Room for a title | "upper third a calm, plain, warm cream wall ... left empty as space for a title" |
| Faint background extras | "very faint, pale, ghost-like outlines of a few other round cookies around the rim" |
| Remove one thing, keep everything | Edit image: "Remove the [thing] from the [place]. Leave [what remains]. Change nothing else." |
| Refer to a subject image on GPT Image models | Name it in the prompt, as Firefly's tooltip suggests: "Add a hat to the cat" |

## Wording that backfired

| Wording | What happened | Instead |
|---|---|---|
| Naming the thing to avoid ("no [thing]") | Tends to add it | Describe the wanted thing precisely, for example "plump wrinkled purple-brown raisins, big pale rolled-oat flakes, mostly bare golden dough" |
| Posture verbs on objects ("tilted forward", "leaning back") | Grew stick legs | Describe the pose as an object would hold it: "resting flat", "tipped toward the viewer like a coin seen at an angle" |
| Exact small-feature counts ("only six raisins") | Ignored | "a few ... spaced far apart, mostly bare dough"; retouch if it matters |
| Opening with the old scene when a new character enters | New character left out entirely | Lead with the new character; drop the old scene reference |
| A scene reference with heavy brushwork | Brushwork copied onto the new page | Use the clean character sheet as the style guide; describe the room |
| "No lettering" alone on a model sheet | Still added labels sometimes | Add "Clean turnaround sheet"; crop labels; or regenerate |

## Naming look-alikes without the trigger word

When a cast member's usual name contains a word you need to keep out of every prompt, describe it instead. Examples from the picture book:

- a chip cookie: "golden-brown drop cookie studded with big dark brown chunks"
- a blossom cookie: "peanut butter cookie with a dark brown candy kiss pressed into its top"
- a crispy rice treat: "pale rectangular crispy rice treat made of puffed rice and marshmallow, no branding"

## Model quirks seen

- **Nano Banana Pro:** best adherence; keeps character from references; still drifts on counts and finish between pages. Defaults to smiling faces.
- **Nano Banana 2:** good expressions and palette on character sheets; ignores counts; small dark features can read as something else at thumbnail size.
- **Firefly Image 5:** 1,024-character prompt cap; strong on one feature (clear eyebrows) but turned flat discs into balls and curled slabs.
- Results on any model change between runs of the same prompt. When a result is close, fix with Edit image rather than rerolling.
