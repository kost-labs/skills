# MELD Score (Model for End-Stage Liver Disease)

## Purpose
Estimate severity of chronic liver disease and support transplant prioritization. Covers original MELD (2001) and MELD 3.0 (US OPTN since July 2023).

## Intended Population
Adults with chronic liver disease. Not intended for acute liver failure.

## Inputs
| Name | Unit | Required | Notes |
|------|------|----------|-------|
| Bilirubin | mg/dL | Yes | Total bilirubin |
| INR | - | Yes | International normalized ratio |
| Creatinine | mg/dL | Yes | Serum creatinine |
| Sodium | mEq/L | MELD 3.0 | Serum sodium |
| Albumin | g/dL | MELD 3.0 | Serum albumin |
| Sex | male/female | MELD 3.0 | Female term applies only to candidates 18 or older at registration (OPTN) |
| Dialysis | yes/no | MELD 3.0 | Dialysis twice in the past week, or 24 hours of CVVHD in the past week |

## Algorithm (Original MELD)
`MELD = 3.78 * ln(bilirubin) + 11.2 * ln(INR) + 9.57 * ln(creatinine) + 6.43`

Implementation details may vary by transplant system. Some systems apply value floors, caps, or dialysis adjustments. Follow local transplant policies and calculators.

## Algorithm (MELD 3.0, current US OPTN allocation)
US OPTN liver allocation has used MELD 3.0 since 13 July 2023 for candidates age 12 and older (Kim WR et al., Gastroenterology 2021;161:1887-1895).

`MELD 3.0 = 1.33*(female) + 4.56*ln(bili) + 0.82*(137 - Na) - 0.24*(137 - Na)*ln(bili) + 9.09*ln(INR) + 11.14*ln(Cr) + 1.85*(3.5 - albumin) - 1.83*(3.5 - albumin)*ln(Cr) + 6`

Bounds, applied before calculating:
- Bilirubin, INR, creatinine: values below 1.0 are set to 1.0
- Creatinine: maximum 3.0 mg/dL; set to 3.0 if on dialysis as defined in Inputs
- Sodium: bounded to 125 to 137 mEq/L
- Albumin: bounded to 1.5 to 3.5 g/dL
- Round the result to the nearest integer
- female = 1 for a female candidate 18 or older, otherwise 0

## Output
MELD score (typically rounded to nearest integer).

## Interpretation
Higher scores indicate greater disease severity and higher short-term mortality risk. Use local transplant policies and guidelines.

## Limitations
- Not validated for acute liver failure or pediatric populations.
- Original MELD omits sodium, albumin and sex. Use MELD 3.0 for current US allocation; other countries may use MELD-Na or other versions.
- Use the official OPTN calculator for any allocation decision.

## Example
Bilirubin 2.0, INR 1.8, creatinine 1.2:
- MELD = 3.78*ln(2.0) + 11.2*ln(1.8) + 9.57*ln(1.2) + 6.43
- MELD ~= 17 (rounded)

MELD 3.0, male, bilirubin 6.0, Na 131, INR 1.5, creatinine 1.5, albumin 2.2 (Kim 2021, Table 4):
- 4.56*ln(6.0) = 8.17; 0.82*6 = 4.92; -0.24*6*ln(6.0) = -2.58; 9.09*ln(1.5) = 3.69
- 11.14*ln(1.5) = 4.52; 1.85*1.3 = 2.41; -1.83*1.3*ln(1.5) = -0.96; + 6
- MELD 3.0 = 26.15, rounded 26 (matches the published value)
- Same values in a female candidate: 27.48, rounded 27 (published 27)

## References
See: [references/critical-care-sources.md](../references/critical-care-sources.md)
