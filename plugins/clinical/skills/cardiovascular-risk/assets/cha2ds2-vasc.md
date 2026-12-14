# CHA2DS2-VASc Score

## Purpose
Estimate stroke risk in patients with nonvalvular atrial fibrillation.

## Intended Population
Adults with atrial fibrillation or atrial flutter. Not intended for valvular AF.

## Inputs
| Criterion | Points | Notes |
|-----------|--------|-------|
| Congestive heart failure or LV dysfunction | 1 | Clinical HF or reduced EF |
| Hypertension | 1 | Treated or untreated |
| Age >= 75 years | 2 | - |
| Diabetes mellitus | 1 | - |
| Stroke, TIA, or thromboembolism history | 2 | - |
| Vascular disease | 1 | Prior MI, PAD, or aortic plaque |
| Age 65 to 74 years | 1 | - |
| Sex category (female) | 1 | Biological sex |

## Algorithm
Sum points across all criteria. Score range: 0 to 9.

## Output
CHA2DS2-VASc total score.

## Interpretation
Higher scores indicate higher annual stroke risk. Use local AF guidelines to determine anticoagulation thresholds.

## Guideline Variants
The 2024 ESC/EACTS AF guideline (Van Gelder IC et al., Eur Heart J 2024;45:3314-3414) uses CHA2DS2-VA, which drops the sex category (score range 0 to 8; anticoagulation recommended at >=2, considered at 1). The 2023 ACC/AHA/ACCP/HRS AF guideline (Joglar JA et al., Circulation, doi:10.1161/CIR.0000000000001193) still names CHA2DS2-VASc as a validated score. State which variant and guideline the user is applying.

## Limitations
- Use clinical judgment and shared decision making.
- Not validated for rheumatic mitral stenosis or mechanical heart valves.

## Example Calculation
Female, age 70, hypertension, diabetes, no prior stroke, no vascular disease:
- Age 65 to 74 = 1
- Female sex = 1
- Hypertension = 1
- Diabetes = 1
- Total score = 4

## References
See: [references/cardiovascular-risk-sources.md](../references/cardiovascular-risk-sources.md)
