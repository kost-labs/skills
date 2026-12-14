# MME Calculation Guide (CDC 2022 Conversion Factors)

## Step 1: Calculate Daily Dose

For each opioid:
- Daily dose (mg/day) = dose per unit * units per day

## Step 2: Apply Conversion Factor

MME per opioid = daily dose (mg/day) * conversion factor

## Step 3: Sum Total MME

Total daily MME = sum of all opioid MME values

## CDC Conversion Factors (2022 Clinical Practice Guideline)

These are the factors in the 2022 CDC Clinical Practice Guideline table "Morphine milligram equivalent doses for commonly prescribed opioids for pain management". CDC calls that table its sole resource for MME conversion factors; it replaces the 2016 guideline's table.

| Opioid | Conversion Factor |
|--------|-------------------|
| Codeine | 0.15 |
| Fentanyl transdermal (in mcg/hr) | 2.4 |
| Hydrocodone | 1.0 |
| Hydromorphone | 5.0 |
| Methadone | 4.7 |
| Morphine | 1.0 |
| Oxycodone | 1.5 |
| Oxymorphone | 3.0 |
| Tapentadol\* | 0.4 |
| Tramadol\*\* | 0.2 |

\* Tapentadol is a µ-receptor agonist and norepinephrine reuptake inhibitor. MMEs reflect only its µ-receptor agonist activity; it is unknown whether it causes overdose in the same dose-dependent way as pure µ-receptor agonists.

\*\* Tramadol is a µ-receptor agonist and norepinephrine and serotonin reuptake inhibitor. The same caveat applies.

## Special Cases

- **Fentanyl transdermal:** the factor applies to the patch rate, so MME/day = mcg/hr × 2.4.
- **Methadone:** the 2022 guideline uses a single factor (4.7) for calculating MME. This is for estimating total daily dose and overdose risk only. Methadone's conversion to and from other opioids is non-linear and depends on dose, so never use 4.7 to convert a patient onto or off methadone.
- **MME is not an equianalgesic dose.** Do not use calculated MME to choose a dose when switching opioids; consult FDA-approved labeling and specialist resources.

## Sources

- Dowell D, Ragan KR, Jones CM, Baldwin GT, Chou R. CDC Clinical Practice Guideline for Prescribing Opioids for Pain — United States, 2022. MMWR Recomm Rep 2022;71(No. RR-3):1–95. https://www.cdc.gov/mmwr/volumes/71/rr/rr7103a1.htm (conversion-factor table under Recommendation 4/5, "Selecting Opioids and Determining Opioid Dosages").
- CDC, 2022 CDC Clinical Practice Guideline for Prescribing Opioids Implementation Guide v2022.1.1 (CDC and ASTP/ONC), which reproduces the table: https://fhir.org/guides/cdc/opioid-cds/2022.1.1/
- CDC, Opioid NDC and Oral MME Conversion File Update (states the 2022 table is CDC's sole MME conversion resource): https://archive.cdc.gov/www_cdc_gov/opioids/data-resources/index.html

## Documentation Template

- Opioid 1: name / route / dose / frequency = ___ mg/day
- Conversion factor: ___
- MME: ___
- Opioid 2: ...
- Total daily MME: ___
