# Cardiovascular Risk Sources

## Licensing Note
All scoring systems and formulas here are derived from published research or official guidelines and are freely implementable with proper citation. This project uses original descriptions and does not copy proprietary content.

## ASCVD Pooled Cohort Equations
- ACC/AHA Guideline on the Assessment of Cardiovascular Risk (Circulation 2014). Coefficients and baseline survival values in the pooled cohort equations table.
- Goff DC Jr, et al. Circulation 2014;129:S49-S73. (Derivation and validation).
- Worked example (55-year-old profile, White men 5.3%): Goff 2013 guideline appendix table B, https://pmc.ncbi.nlm.nih.gov/articles/PMC4700825/table/T12

## PREVENT (current US guidelines; not implemented here)
- Khan SS, et al. Development and validation of the American Heart Association PREVENT equations. Circulation 2024;149:430-449. doi:10.1161/CIRCULATIONAHA.123.067626. https://pmc.ncbi.nlm.nih.gov/articles/PMC10910659/ (PCE calibration slopes 0.54 female, 0.50 male: over-estimation)
- 2026 ACC/AHA multisociety guideline on the management of dyslipidemia. JACC, doi:10.1016/j.jacc.2025.11.016; Circulation, doi:10.1161/CIR.0000000000001423 (published 13 Mar 2026; PREVENT-ASCVD bands <3%, 3% to <5%, 5% to <10%, >=10%). Summary: https://newsroom.heart.org/news/accaha-issue-updated-guideline-for-managing-lipids-cholesterol
- 2025 AHA/ACC guideline for high blood pressure in adults. Hypertension, doi:10.1161/HYP.0000000000000249 (uses PREVENT 10-year risk).

## CHA2DS2-VASc
- Lip GYH, et al. Chest 2010;137:263-272. (Score derivation)
- AAFP clinical guidance table listing CHA2DS2-VASc criteria and points.
- Van Gelder IC, et al. 2024 ESC/EACTS Guidelines for the management of atrial fibrillation. Eur Heart J 2024;45:3314-3414. doi:10.1093/eurheartj/ehae176. (CHA2DS2-VA, sex category removed; >=2 Class I, 1 Class IIa.) Author summary: Rienstra M, et al. Europace 2024;26:euae298, https://academic.oup.com/europace/article/26/12/euae298/7931832
- Joglar JA, et al. 2023 ACC/AHA/ACCP/HRS Guideline for the diagnosis and management of atrial fibrillation. Circulation, doi:10.1161/CIR.0000000000001193. (Keeps CHA2DS2-VASc as a validated score.)

## HAS-BLED
- Pisters R, et al. Chest 2010;138:1093-1100. (Score derivation)
- AAFP clinical guidance table listing HAS-BLED criteria and point definitions.

## Framingham Risk Score (General CVD)
- Framingham Heart Study: General CVD risk profile coefficients and baseline survival values.
- D'Agostino RB Sr, et al. Circulation 2008;117:743-753. (General CVD risk profile).

## HEART Score
- Six AJ, et al. (HEART score derivation and validation)
- HEART score application review (open access, PMC).

## CURB-65
- NICE guideline NG250: Pneumonia in adults (CURB-65 criteria and risk stratification).
- Lim WS, et al. Thorax 2003;58:377-382. (Derivation of CURB-65; urea >7 mmol/L.) https://pmc.ncbi.nlm.nih.gov/articles/PMC1746657/

## Wells DVT and PE Scores
- NICE guideline NG158: Venous thromboembolic diseases (Wells criteria for DVT and PE, two-level interpretation).
- Wells PS, et al. Lancet 1997;350:1795-1798. (Original DVT score)
- Wells PS, et al. N Engl J Med 2003;349:1227-1235. (Modified two-level DVT score adding previously documented DVT; the version NICE NG158 table 1 adapts)
- Wells PS, et al. Ann Intern Med 2001;135:98-107. (PE score)
