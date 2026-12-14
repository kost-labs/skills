# Instructional Design

## Contents
- [Adult learners at work](#adult-learners-at-work)
- [Learning objectives](#learning-objectives)
- [Module anatomy](#module-anatomy)
- [Scenario design](#scenario-design)
- [Writing style](#writing-style)
- [Media choices](#media-choices)
- [Course-level structure](#course-level-structure)

## Adult learners at work

Design against these facts, not around them: adults learn what they can use, resent time-wasting, bring experience worth activating, and are doing this training because they must. Consequences: lead every module with job relevance ("this is the call you'll get on a Tuesday"); respect prior knowledge (offer a pre-test skip path for experienced staff where the regulation allows); keep total seat time honest — a 30-minute course that teaches beats a 90-minute course that covers.

## Learning objectives

Terminal objectives = what the learner can *do* after the course, observable and assessable. Formula: condition + behavior + standard where useful.

- Weak: "Understand HIPAA privacy rules."
- Strong: "Given a request for patient information, determine whether it requires authorization, is permitted without authorization, or must be refused."

Use action verbs at the right cognitive level (identify, distinguish, apply, respond-to, report); "know/understand/be aware of" are banned — they hide the assessment. Enabling objectives (per module) roll up to terminal objectives (per course). 3–7 terminal objectives per course; more means the course should split.

## Module anatomy

Per 5–10 minute module:

1. **Hook** (30–60s): a realistic incident, question, or consequence. Not "In this module we will cover…" — start in the middle of the problem.
2. **Core content** (2–4 min): one concept cluster, taught through workplace-concrete examples. Rule of one: one module, one main idea.
3. **Practice** (1–3 min): scenario decision, sorting exercise, or "what's wrong with this picture". Practice is where learning happens; content merely enables it.
4. **Recap** (30s): 3–5 key points, stated as behaviors ("Do X. Never Y. When unsure, ask Z.").

Knowledge checks inside modules are ungraded practice with feedback; the graded assessment lives at course level.

## Scenario design

Scenarios are the engine of compliance training — they convert rules into judgment:

- Build from real incident patterns for the audience (front-desk phone requests, hallway conversations, mis-sent faxes/emails, needlestick during cleanup, unlabeled spray bottle).
- Decision points with 3–4 plausible options — distractors are *reasonable-but-wrong* actions people actually take, not strawmen.
- Feedback explains consequences, not just correctness ("The daughter may well be authorized — but you haven't verified it; here's what verification looks like in your practice").
- Escalate difficulty: early scenarios have one issue; later ones stack a time pressure or a sympathetic bad actor.
- One branching mini-simulation per course beats ten flat questions for engagement — but flat scenarios are fine everywhere else; don't gold-plate.

## Writing style

- Second person, active voice, present tense: "You answer the phone…"
- Reading level ~7th–8th grade for all-staff courses; define every acronym at first use per module (learners take modules out of order on refreshers).
- Max ~150 words per screen-equivalent; break with visuals, scenario beats, or interactions.
- Concrete beats abstract everywhere: "a patient's name on a sign-in sheet visible to the waiting room" not "inappropriately disclosed identifiers".
- Tone: respectful colleague, zero condescension, light humor acceptable, fear-mongering not — but honest stakes (fines, license, patient harm) stated plainly once.
- Accessibility: alt text for instructional images, captions/transcripts for audio-video, don't encode meaning in color alone, keyboard-navigable interactions. WCAG 2.1 AA is the common legal floor (e.g., the DOJ ADA Title II web rule for state/local governments; some client contracts require it); target WCAG 2.2 AA (W3C Recommendation, Dec 2024), which adds criteria such as focus not obscured, target size, and accessible authentication.

## Media choices

Text+graphics is the workhorse: cheapest to build, fastest to update when regulations change, easiest to translate. Add audio/video only where it earns its maintenance cost (scenario dramatizations, demonstrations of physical procedures like PPE donning). Prefer many small illustrations of *decisions* over polished production value — compliance content changes; expensive video rots. AI-generated narration/imagery is fine for scale but review every clinical/procedural depiction for accuracy.

## Course-level structure

```
Course
├── Orientation (2 min): why, what's covered, how completion works
├── Modules 1..N (5–10 min each, ordered simple→complex, each self-contained for refresher reuse)
├── Summary module: integrated scenario touching multiple objectives
├── Graded assessment
└── Attestation + certificate
```

Version the whole package; on regulation changes, patch the affected module and bump the course version — modular structure is what makes annual refreshes cheap.
