# Parkland Formula (Burn Resuscitation)

## Purpose
Estimate initial fluid resuscitation volume after burn injury.

## Current Recommendation (read first)
The American Burn Association 2023 guideline on burn shock resuscitation recommends starting adults with burns >=20% TBSA at **2 mL/kg/%TBSA** over 24 hours (not the classic Parkland 4 mL/kg/%TBSA), then titrating to urine output (adult target 0.5 mL/kg/h), to reduce over-resuscitation. Consider albumin, especially in larger burns. The classic 4 mL Parkland formula below is kept for reference and history.

## Intended Population
Adults with burns >=20% total body surface area (TBSA), the scope of the 2023 ABA guideline. Children are often resuscitated at lower TBSA thresholds; follow the burn-center protocol. Use clinical judgment and adjust for inhalation injury and comorbidities.

## Inputs
| Name | Unit | Required | Notes |
|------|------|----------|-------|
| Weight | kg | Yes | Actual body weight |
| %TBSA burned | % | Yes | Use rule of nines or Lund-Browder chart |
| Age group | pediatric/adult | Yes | Pediatric formula may differ |

## Algorithm
### Current adult starting estimate (ABA 2023)
`Starting estimate (24h) = 2 mL * weight_kg * %TBSA`
- Titrate the hourly rate to urine output (adult target 0.5 mL/kg/h) rather than giving a fixed volume.

### Classic Parkland (Adults; historical, Baxter 1968)
`Total volume (24h) = 4 mL * weight_kg * %TBSA`
- Give 50% in first 8 hours from time of burn.
- Give remaining 50% over next 16 hours.

### Pediatric modification (common)
`Total volume (24h) = 3 mL * weight_kg * %TBSA + maintenance fluids`
- Not verified here against the ABA guideline or Advanced Burn Life Support material; confirm the pediatric starting rate and urine output target with the burn-center protocol.

## Output
Total 24-hour fluid volume and first 8-hour volume.

## Interpretation
Adjust based on urine output, hemodynamics, and ongoing losses. Use burn center protocols when available.

## Limitations
- Formula provides initial estimate only.
- Over-resuscitation ("fluid creep") risks are significant; this is why the ABA moved the adult starting estimate to 2 mL/kg/%TBSA.
- Any formula volume is a starting point; hourly titration to urine output and perfusion governs actual fluid given.

## Example
Adult, 70 kg, 20% TBSA:
- Current starting estimate: 2 * 70 * 20 = 2800 mL in 24 hours; urine output target 0.5 * 70 = 35 mL/h
- If the local protocol keeps the classic split (half in the first 8 hours from burn): 1400 mL over 8 hours = 175 mL/h, then titrate
- Classic Parkland for comparison: 4 * 70 * 20 = 5600 mL in 24 hours (2800 mL in first 8 hours, 2800 mL over next 16)

## References
See: [references/pediatrics-calculators-sources.md](../references/pediatrics-calculators-sources.md)
