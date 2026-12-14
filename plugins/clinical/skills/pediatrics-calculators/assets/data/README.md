# Growth Chart Data Files

This directory stores the local data tables used by the CDC 2000 growth charts and WHO 2006 growth standards.

## Bundled Data
The data files are bundled with this skill in the folders below; there is nothing to download. To refresh them, replace the files with current copies from the official sources listed in [NOTICE.md](NOTICE.md).

Licensing differs by source: the WHO files are not covered by the repository's MIT licence. See [NOTICE.md](NOTICE.md).

## Expected Files

### CDC (2000) z-score tables
Stored in `skills/pediatrics-calculators/assets/data/cdc/`:
- `wtage.csv` (weight-for-age z-score LMS tables)
- `statage.csv` (stature-for-age z-score LMS tables)
- `bmiagerev.csv` (BMI-for-age z-score LMS tables)

### WHO (2006) percentile tables
Stored in `skills/pediatrics-calculators/assets/data/who/`:
- `WHO-Boys-Weight-for-age-Percentiles.csv`
- `WHO-Girls-Weight-for-age-Percentiles.csv`
- `WHO-Boys-Length-for-age-Percentiles.csv`
- `WHO-Girls-Length-for-age-Percentiles.csv`
- `WHO-Boys-Weight-for-length-Percentiles.csv`
- `WHO-Girls-Weight-for-length-Percentiles.csv`
- `WHO-Boys-Head-Circumference-for-age-Percentiles.csv`
- `WHO-Girls-Head-Circumference-for-age-Percentiles.csv`

## Notes
- Keep these file names (no spaces) so automated parsing can find them.
- These files are source data only and should be treated as read-only.

## References
See: [references/pediatrics-calculators-sources.md](../../references/pediatrics-calculators-sources.md)
