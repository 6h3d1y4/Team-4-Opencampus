# Glossary

One entry per term, variable or code the project uses. Keep the canonical name, the meaning, the unit and anything that is easy to get wrong.

| Term | Meaning | Unit / values | Notes |
|---|---|---|---|
| Turnover (`Umsatz`) | Revenue of one product group on one day; the target variable | currency not stated | Not item counts. Shows what was sold, not what customers wanted (sold-out days are not marked). |
| Product group (`Warengruppe`) | 1 Bread, 2 Rolls, 3 Croissants, 4 Confectionery, 5 Cakes, 6 Seasonal bread | code 1–6 | Seasonal bread only Oct–Jan; confectionery has no rows on 53 days. |
| Decision time | Afternoon of the day before the forecast day | – | Sets what counts as known in advance (canvas block 6). |
| Kiel Week (`KielerWoche`) | Sailing festival in Kiel, 9 days per year | 0/1 | Only 5 Kiel Weeks fall into the sales data (2014–2018). |
| MAPE | Mean absolute percentage error: average of abs(actual − forecast) / actual | % | Course metric, computed per product group. Treats too high and too low the same; large on low-turnover days. |
| Baseline (last year) | Turnover of the same group 364 days earlier; Kiel Week/holidays matched to last year's corresponding day | turnover | The benchmark every model must beat. |
| D, D−1, D−2 | Forecast day, decision day (afternoon), day before the decision day | – | Turnover up to D−2 may be used; D−1 and D may not. |
| Leakage | Information that would not be available at decision time reaching the model or evaluation | – | Makes results look better than they will be in use. See canvas block 6. |
| `id` | Row key of sales and Kaggle submission | `YYMMDD` + group, e.g. 1307011 | Unique; always consistent with `Datum` and `Warengruppe`. |
| Cloud cover (`Bewoelkung`) | Mean cloud cover of the day | octas, 0 (clear) – 8 (overcast) | Missing 2017-10-30 – 2017-11-08. Observed, not forecast. |
| Temperature (`Temperatur`) | Mean temperature of the day in Kiel | °C | Observed, not forecast. |
| Wind speed (`Windgeschwindigkeit`) | Mean wind speed of the day | m/s | Observed, not forecast. |
| Weather code (`Wettercode`) | WMO present-weather code of the day | 0–99 (41 codes occur) | Missing on 26 % of days, mostly calm/warm days: probably "nothing notable", not random. |
| Day without sales | A date with no sales row in any product group | – | 38 days in 2013–2018, mostly public holidays. Whether these mean "closed" is decision D1. |
| Public holiday (SH) | Statutory holiday in Schleswig-Holstein | date list `data/public_holidays_sh.csv` | Not the same as a closed day: the shop opens on Easter Monday, Ascension, 3 Oct. Reformation Day only from 2018 (and 2017 one-off). |
| School holiday (SH) | School holiday period in Schleswig-Holstein, first and last day included | date ranges `data/school_holidays_sh.csv` | From KMK; includes the Friday bridge day after Ascension. No winter holidays in SH. |
| Reference day (`ref_date`) | The comparable day one year earlier: 364 days back; for Kiel Week, public holidays, 24 and 31 Dec the matching day last year | date | 350–385 days back. |
| `turnover_last_year` | Turnover of the same product group on the reference day | turnover | Only turnover-based variable (P1) and the baseline. Missing on 2,001 of 9,334 training rows, mostly the first year. |
| `day_before_closed_holiday` | Next day is New Year, Good Friday, Christmas Day, Boxing Day, Labour Day or Reformation Day | 0/1 | Shop normally closed on those holidays. |
| `weather_category` | WMO weather code grouped into: no notable weather, rain, snow, fog, thunderstorm | category | Missing code = no notable weather (D5). |
| `temperature_band` | Temperature as category | cold < 5, mild 5–15, warm 15–25, hot ≥ 25 °C | Cut-offs proposed by the agent. |
| Index (vs. normal days) | Turnover of a day divided by the mean turnover of normal days with the same product group, weekday, month and year | ratio, 1.00 = normal | Normal day = not a public holiday, Kiel Week, New Year's Eve or day before a closed holiday. Used in `first_hypotheses.ipynb`. |
