# qSOFA

## Purpose
Bedside prognostic score: flags adults with suspected infection outside the ICU who are at higher risk of poor outcomes. It is not a standalone sepsis screening tool.

## Intended Population
Adults with suspected infection outside the ICU.

## Inputs
| Criterion | Points | Notes |
|-----------|--------|-------|
| Respiratory rate >=22/min | 1 | - |
| Altered mentation (GCS <15) | 1 | - |
| Systolic BP <=100 mmHg | 1 | - |

## Algorithm
Sum points across the three criteria. Score range: 0 to 3.

## Output
qSOFA total score.

## Interpretation
A score >=2 suggests higher risk of poor outcomes and prompts further evaluation. A score <2 does not rule out sepsis.

## Limitations
- Not a diagnostic test for sepsis.
- Surviving Sepsis Campaign 2021 recommends against using qSOFA, compared with SIRS, NEWS or MEWS, as a single screening tool for sepsis or septic shock (strong recommendation, moderate-quality evidence; Evans L et al., Intensive Care Med 2021;47:1181-1247). Low sensitivity means many patients with sepsis score <2.
- Use alongside clinical judgment and local sepsis protocols.

## Example
RR 26, SBP 98, GCS 15:
- Score = 2 (higher risk of poor outcome; still assess for sepsis with local screening and clinical judgment)

## References
See: [references/critical-care-sources.md](../references/critical-care-sources.md)
