---
name: compliance-training-authoring
description: >-
  Design and write workplace training courses — especially mandated compliance
  training (HIPAA, OSHA bloodborne pathogens, hazard communication, harassment
  prevention, and similar) — with sound instructional design, defensible
  assessments, and completion records that satisfy auditors. Use this skill
  whenever the user wants to create, outline, script, or review a training
  course, module, lesson, quiz, or curriculum; build content for an LMS
  (LearnHouse, Moodle, SCORM-based platforms); write learning objectives or
  assessment questions; or figure out what a compliance training must legally
  cover and how completion must be documented. Trigger it even for casual asks
  like "help me make a HIPAA training for a dental office" or "turn this
  policy document into a course."
---

# Compliance Training Authoring

This skill builds training that does two jobs at once: actually teaches (adults, at work, with no patience for filler) and survives scrutiny (a regulator or auditor asking "show me your training program"). Compliance training has a bad reputation precisely because most of it does neither; the goal here is training that does both without becoming expensive to build or maintain.

## How to use this skill

| Task | Reference file |
|---|---|
| Objectives, module structure, adult-learning craft, writing style, scenario design | `references/instructional-design.md` |
| What HIPAA/OSHA-type trainings must cover, refresher cadence, records & attestation | `references/compliance-requirements.md` |
| Assessments, quiz item writing, certificates, SCORM/xAPI, LearnHouse specifics | `references/delivery-and-assessment.md` |

## Workflow for a new course

1. **Start from the requirement, not the content.** For mandated training, pull the actual regulatory elements (see compliance-requirements.md) into a coverage checklist — that checklist is both your outline skeleton and your audit evidence. For non-mandated training, start from observable job behaviors instead.
2. **Write terminal objectives first** — 3–7 per course, each an observable behavior ("identify which disclosures require patient authorization"), never "understand X". Every module, scenario, and quiz item traces to one. Content that serves no objective gets cut.
3. **Structure into short modules** (5–10 minutes each): hook (why this matters to *this* learner's job) → concept with concrete workplace examples → scenario practice → key-points recap. A 60-minute annual training is 6–8 modules, not one lecture.
4. **Anchor everything in the learner's actual workplace.** A dental front-desk HIPAA course uses appointment reminders, sign-in sheets, and small-office sightline problems — not hospital examples. Ask about the audience's real tasks before writing; generic content is the #1 quality killer.
5. **Write the assessment from the objectives, not the content.** Scenario-based items ("A patient's daughter calls asking about test results — what do you do?") over recall items. Passing threshold, retake policy, and question pools per delivery-and-assessment.md.
6. **Ship with the records story solved**: completion criteria, certificate contents, roster export, and retention duration defined per the applicable regulation — before the first learner enrolls.

## Output conventions

Author as markdown, one file per module, with a course manifest:

```yaml
# course.yaml
course: HIPAA Essentials for Dental Practices
version: "1.0"
audience: All workforce members, dental office setting
regulatory_basis: ["45 CFR 164.530(b)(1)", "45 CFR 164.308(a)(5)"]
duration_min: 45
objectives: [OBJ-1: ..., OBJ-2: ...]
modules: [01-why-hipaa.md, 02-phi-basics.md, ...]
assessment: {pass_score: 80, pool: 20, served: 10, retakes: unlimited-with-review}
records_retention: 6 years
```

Module files carry front matter (`module`, `objectives_covered`, `duration_min`) — this makes coverage traceable (requirement → objective → module → quiz items) exactly like a requirements trace, and platform migration trivial. Import into the LMS as the last step, not the medium you author in.

## Quality bar

- Every regulatory element maps to at least one module AND one assessment item — the coverage matrix proves it.
- No wall-of-text slides: max ~150 words per screen-equivalent; scenarios and micro-interactions carry the load.
- A subject-matter reviewer (e.g., licensed trainer for OSHA BBP live components) signs off before release; note in the manifest who and when.
- Course version bumps when regulations or content change; completion records always reference the version taken.
- This skill drafts training content; it does not render legal advice on what a specific organization is required to do — jurisdiction and industry specifics need verification against current regulations (they change) and, where material, qualified review.
