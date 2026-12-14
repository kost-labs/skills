# Friedewald LDL

## Purpose
Estimate LDL cholesterol from standard lipid panel values.

## Intended Population
Adults with fasting or non-fasting lipid panels when triglycerides are not markedly elevated.

## Inputs
| Name | Unit | Required | Valid Range | Notes |
|------|------|----------|-------------|-------|
| Total cholesterol (TC) | mg/dL | Yes | >0 | - |
| HDL cholesterol | mg/dL | Yes | >0 | - |
| Triglycerides (TG) | mg/dL | Yes | >0 | Invalid if TG > 400 mg/dL |

## Algorithm
`LDL = TC - HDL - (TG / 5)`

## Output
Estimated LDL-C in mg/dL.

## Interpretation
Use standard lipid guidelines and risk assessment frameworks. If TG > 400 mg/dL, use a direct LDL assay or an alternative method.

## Limitations
- Inaccurate at high TG or very low LDL.
- May underestimate LDL in certain dyslipidemias.
- The fixed TG/5 term underestimates LDL-C as TG rises and at low LDL-C. With TG about 150 to 400 mg/dL or estimated LDL-C <70 mg/dL, prefer a newer equation if the lab reports one: Martin-Hopkins (adjustable TG:VLDL-C factor from a 180-cell table; Martin SS et al., JAMA 2013;310(19):2061-2068) or Sampson/NIH (validated to TG 800 mg/dL; Sampson M et al., JAMA Cardiol 2020;5(5), doi:10.1001/jamacardio.2020.0013). Neither is implemented here.

## Example Calculation
TC 200, HDL 50, TG 150:
- LDL = 120 mg/dL

## References
See: [references/renal-metabolic-sources.md](../references/renal-metabolic-sources.md)
