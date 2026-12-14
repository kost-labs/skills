# Delivery, Assessment & Platforms

## Contents
- [Assessment design](#assessment-design)
- [Writing quiz items](#writing-quiz-items)
- [Certificates & completion](#certificates--completion)
- [Platform-agnostic packaging](#platform-agnostic-packaging)
- [SCORM / xAPI in brief](#scorm--xapi-in-brief)
- [LearnHouse notes](#learnhouse-notes)
- [Live/blended components](#liveblended-components)

## Assessment design

- **Purpose**: demonstrate the learner can apply the objectives — and generate the defensible record. Both matter.
- **Pass threshold**: 80% is the industry default for compliance; state it in the manifest and certificate.
- **Question pools**: author 2–3× the served count per objective (pool of 20–30, serve 10); randomize selection and option order — makes retakes meaningful and answer-sharing less effective.
- **Retakes**: unlimited-with-review is standard for compliance (the goal is everyone eventually competent, documented); force re-review of the missed objective's module before retake where the platform allows.
- **Blueprint**: every terminal objective gets ≥2 items; item count proportional to objective criticality, not content length.
- Ungraded knowledge checks throughout modules; the graded event at the end. Don't grade practice — it teaches learners to game rather than try.

## Writing quiz items

- Scenario stem first: situation → question. "A coworker asks you to look up her neighbor's chart 'just to check on him.' What do you do?" beats "Which of the following is true about the minimum necessary standard?"
- One unambiguously best answer; distractors are actions real people take (looking it up "quickly", asking the neighbor's nurse, telling the coworker to ask the front desk).
- No "all of the above"/"none of the above", no negatively-worded stems ("which is NOT…") unless the negative is the actual job skill, no trick questions — the goal is discrimination between competent and not-yet, not gotchas.
- Feedback on wrong answers teaches: cite the rule, show the consequence, point to the module section.
- Plausible-length parallel options (the longest option being correct is the oldest tell in testing).
- Review pass: read each item asking "could a competent employee get this wrong for a defensible reason?" If yes, fix the item.

## Certificates & completion

Certificate contents: learner name, course title + **version**, completing organization, completion date, score (or pass), seat-time if tracked, regulatory basis line ("Satisfies 29 CFR 1910.1030(g)(2) annual training requirement" — only when the full requirement including any live component is actually met), certificate ID, issuer. Auto-issue on pass + attestation; store centrally (the learner's copy is a convenience, the org's roster is the record). Expiry/renewal: encode the refresher cadence (e.g., valid 12 months) so reminder automation can key off it; renewal reminders keep learners from lapsing.

## Platform-agnostic packaging

Author in markdown + manifest (per SKILL.md conventions); treat the LMS as a rendering target. Migration path per platform: markdown → LMS-native blocks (LearnHouse), → SCORM zip (legacy enterprise LMSs), → plain web + your own tracking (self-hosted). Keep assessments as structured data (YAML/JSON item banks: stem, options, key, feedback, objective ID) — item banks outlive platforms and enable the coverage matrix.

## SCORM / xAPI in brief

- **SCORM 1.2** remains the lowest common denominator legacy LMSs accept: zipped web content + `imsmanifest.xml`; reports completion/score/time to the LMS runtime API. Authoring tools (Articulate, iSpring) or open-source wrappers can package HTML content; needed only when clients demand "give us a SCORM file" for *their* LMS.
- **xAPI (Tin Can)**: statement-based tracking ("learner X completed Y with result Z") to an LRS — richer, modern, but only adopt if a client's ecosystem demands it. Now an IEEE standard (IEEE 9274.1.1-2023, built on xAPI 1.0.3).
- If you host the LMS (LearnHouse/Moodle), you don't need either internally — native tracking + your roster exports suffice. Don't build SCORM packaging until an organization requires it.

## LearnHouse notes

Open-source LMS (Next.js/FastAPI/PostgreSQL; AGPL — fine for hosting a service, review implications if forking); check the GitHub releases page for the current version before committing (1.4.x was marked Latest in a Nov 2026 snapshot, and the main branch already declares 2.0.0). Relevant capabilities: block-based (Notion-style) course editor — markdown content maps over cleanly; quizzes/assignments with submissions; auto-generated completion certificates; user groups + access control (map one group per client org); multi-org support (enterprise feature — check current licensing/edition for the multi-tenant story before relying on it); analytics dashboard; Stripe integration for paid enrollment.

Fit check for compliance training: verify (current version, before commitment) — question pools/randomization depth, attestation capture (a distinct sign-off step; can be a final "assignment" if not native), certificate field customization (version + regulatory line), roster export completeness, and completion-record retention/export on client offboarding. Whatever's missing, decide: plugin/PR (it's open source), external add-on, or manual procedure — and write the decision down before the first organization goes live.

## Live/blended components

Some mandates require interactive access to a qualified trainer (OSHA BBP's Q&A opportunity; some state harassment trainings require interactivity). Blended pattern: self-paced modules + scheduled live Q&A (group video session or documented office-hours channel with the qualified trainer — e.g., an NP for BBP) + records noting the trainer and Q&A mechanism. Document the live component in the completion record; it's the piece purely self-paced programs skip and auditors notice.
