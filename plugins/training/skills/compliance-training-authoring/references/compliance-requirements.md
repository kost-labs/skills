# Compliance Training Requirements

What mandated trainings must cover, how often, and what records prove it. **Regulations change and states add layers — verify current text (eCFR, agency sites, state codes) before finalizing any course, and note the verification date in the course manifest.** This file reflects the federal landscape as of mid-2026.

## Contents
- [HIPAA (healthcare workforce)](#hipaa-healthcare-workforce)
- [OSHA Bloodborne Pathogens](#osha-bloodborne-pathogens)
- [OSHA Hazard Communication](#osha-hazard-communication)
- [Other common mandates](#other-common-mandates)
- [Records & attestation](#records--attestation)
- [Coverage matrix pattern](#coverage-matrix-pattern)

## HIPAA (healthcare workforce)

Basis: Privacy Rule 45 CFR 164.530(b) — train all workforce members on policies/procedures relevant to their functions, "within a reasonable period" after joining and after material policy changes. Security Rule 164.308(a)(5) — security awareness and training program for all workforce (addressable specs: security reminders, malicious-software protection, log-in monitoring, password management). No fixed federal refresher interval — annual is the industry-standard defensible cadence.

Content elements a general workforce course must cover: what PHI is (18 identifier categories, forms — spoken/paper/electronic); permitted uses vs. authorization-required disclosures (TPO concept at working level); minimum necessary; patient rights (access, amendment, accounting); safeguards in daily work (workstation, conversations, faxes/email/texting, disposal); breach recognition and internal reporting duty (and the 60-day breach-notification clock as motivation); sanctions for violations; role-specifics for the audience (front desk vs. clinical vs. billing). Security-awareness elements: phishing/social engineering, passwords/MFA, device and remote-work handling, incident reporting.

Trap to avoid: HIPAA training must be *organization-specific* (their policies, their privacy officer's name, their reporting channel). Ship courses with clearly marked customization slots rather than pretending one generic course satisfies 164.530(b).

## OSHA Bloodborne Pathogens

Basis: 29 CFR 1910.1030(g)(2) — for employees with occupational exposure. **Annual** refresher required (within one year of prior training), plus at assignment and when procedures change. The standard enumerates required content — use it as the literal checklist: the standard itself and where to get a copy; epidemiology/symptoms of bloodborne diseases; transmission modes; the employer's **exposure control plan** and how to obtain it; recognizing exposure tasks; use and limitations of controls (engineering, work practice, PPE); PPE selection/donning/doffing/disposal; hepatitis B vaccine (efficacy, safety, free availability); emergency response to blood contact; post-exposure procedures and evaluation; signs/labels/color coding; **an opportunity for interactive questions and answers with a knowledgeable trainer** — pure self-paced e-learning without live Q&A access does not satisfy this; a qualified trainer must be reachable (live session, office hours, or real-time channel). Trainer must be knowledgeable in the subject as it relates to *that workplace*.

## OSHA Hazard Communication

Basis: 29 CFR 1910.1200(h) — at initial assignment and when new hazards are introduced (no fixed annual requirement, but annual refresh is common practice). Content: the standard's requirements; operations with hazardous chemicals present; location of the written hazcom program, chemical inventory, and SDSs; reading GHS labels and SDS sections; physical/health hazards of workplace chemicals; protective measures; the employer's labeling system.

**2024 update**: OSHA's May 20, 2024 final rule revised 1910.1200 to align primarily with GHS Revision 7, and a Jan 15, 2026 final rule pushed the compliance dates back four months. Manufacturers/importers/distributors: substances by May 19, 2026, mixtures by Nov 19, 2027. Employers (update alternative workplace labeling, the written program, and training for newly identified hazards): substances by Nov 20, 2026, mixtures by May 19, 2028. Retrain when updated SDSs/labels reveal new hazards; flag courses built on pre-2024 label/SDS examples for review.

## Other common mandates

| Training | Basis / notes |
|---|---|
| OSHA emergency action plan | 1910.38 — designated employees, plan-specific |
| Workplace violence (healthcare) | State laws + Joint Commission expectations. California: health care facilities fall under Cal/OSHA 8 CCR 3342 (Workplace Violence Prevention in Health Care); SB 553 / Labor Code 6401.9 covers general industry and does not apply where 3342 applies |
| Harassment prevention | State-mandated in CA (SB 1343: 1hr/2hr supervisors, biennial), NY (annual), IL, CT, others — content and cadence are state-specific; verify per client state |
| Infection control | State dental/medical board requirements vary; CDC guidelines as content basis |
| Fraud, waste & abuse | CMS requirement for Medicare Advantage/Part D first tier entities |
| Corporate compliance / code of conduct | OIG program guidance for healthcare entities |

## Records & attestation

What auditors ask for, so build it in from day one:

- **Per-completion record**: learner name, course title + version, completion date, score, time spent (some regs care), attestation timestamp, and for OSHA BBP: trainer name/qualifications and Q&A access mechanism.
- **Attestation**: an explicit "I completed this training and understand my obligations" action — distinct click/signature, stored with timestamp. For policy-based training (HIPAA), pair with attestation to the *policies* themselves.
- **Retention**: OSHA BBP training records — 3 years (1910.1030(h)(2)); HIPAA documentation — 6 years (164.530(j)); pick the longest applicable and say so in the manifest. State rules may extend.
- **Roster exports**: CSV of completions per org per period — the artifact clients actually need at audit/survey time. Make it one click.
- **Version linkage**: records must show *which version* of the course was completed — regulation changes make this matter.

## Coverage matrix pattern

For every mandated course, maintain a matrix: `regulatory element (citation) → objective → module/section → assessment item(s)`. Generate it from module front matter. It serves three audiences: you (nothing missed), the client (proof of adequacy for their compliance officer), and any auditor (instant credibility). This matrix is the compliance-training equivalent of a requirements traceability matrix, and it's rare enough in cheap training products to be a differentiator.
