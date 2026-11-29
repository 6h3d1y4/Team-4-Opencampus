# Decisions

Newest first. One entry per decision taken at a stop point.

## 2026-11-29: Hypotheses to pursue
**Canvas block:** 2, 10
**Decision:** Pursue H2 (stocking up before closed days), H3 (school holidays), H4 (Kiel Week), H6 (weather), H8 (model vs. "same day last year"). The manager fact sheet answers H2, H3, H4 and H6; H8 follows after the model step.
**Reason:** H2-H6 can be answered from the data now; H8 needs a model.
**Alternatives considered:** H1 (weekday per group), H5 (New Year's Eve), H7 (trend): not chosen.
**Decided by:** Team 4

## 2026-11-29: P1 Only last-year turnover as turnover-based variable
**Canvas block:** 6
**Decision:** The only variable built from turnover is the turnover of a comparable day about one year earlier (364 days back; Kiel Week, public holidays, 24 and 31 Dec matched to last year's equivalent).
**Reason:** Kaggle hides the test-year turnover, so turnover from two days earlier cannot be computed for test days. Same variable for validation and Kaggle; matches the baseline.
**Alternatives considered:** Recent turnover only in validation (two different models); filling recent turnover with own forecasts (errors accumulate).
**Decided by:** Team 4

## 2026-11-29: P2 Prepare training data now, Kaggle test rows later
**Canvas block:** 7
**Decision:** The preparation notebook handles the Kaggle test file automatically once `data/test.csv` exists; until then only training rows are prepared.
**Reason:** The test file is only available on Kaggle (login needed).
**Alternatives considered:** Build test rows ourselves (we do not know which date x group combinations Kaggle scores).
**Decided by:** Team 4

## 2026-11-29: P3 Checkpoints of the data preparation
**Canvas block:** 8
**Decision:** Load (row counts vs. course README), merge (9,334 rows, one per date x group), features (no missing weather, turnover variable at least 2 days back, holiday flags match their lists, weekday Monday-Sunday). Split checks belong to the baseline step.
**Reason:** Each compares the pipeline with an independent source.
**Alternatives considered:** Checking only the final table.
**Decided by:** Team 4

## 2026-11-29: D8 implemented – holiday sources
**Canvas block:** 5, 7
**Decision:** Public holidays computed from the SH Sonn- und Feiertagsgesetz § 2 (movable dates from Easter); school holidays typed from the KMK PDFs 2011/12 – 2018/19. Stored as `data/public_holidays_sh.csv` and `data/school_holidays_sh.csv`; sources in `data/README.md`; checked by `checks/test_holidays.py`.
**Reason:** Official sources; plain date lists can be checked by hand; no extra package needed.
**Alternatives considered:** A holiday package (`holidays`); third-party websites.
**Decided by:** Team 4 (implementation by agent, sources to be spot-checked by the team)

## 2026-11-29: D1 Days without any sales are closed days
**Canvas block:** 7
**Decision:** Treat the 38 dates with no sales rows as closed; exclude from training, do not forecast.
**Reason:** Mostly public holidays; a 0 would teach false zero days and breaks MAPE.
**Alternatives considered:** Fill with 0.
**Decided by:** Team 4

## 2026-11-29: D2 Missing confectionery rows are left out
**Canvas block:** 7
**Decision:** Do not create rows for the 53 confectionery gaps.
**Reason:** Gaps cluster in 2013–14 and around Christmas: looks like "not offered", not zero demand; 0 breaks MAPE.
**Alternatives considered:** Fill with 0.
**Decided by:** Team 4

## 2026-11-29: D3 Seasonal bread only in season
**Canvas block:** 7
**Decision:** Train and forecast seasonal bread only for in-season days (late Oct – early Jan).
**Reason:** The bakery sets the season, so it is known in advance.
**Alternatives considered:** Model all year with zeros outside the season.
**Decided by:** Team 4

## 2026-11-29: D4 Missing weather filled with monthly average
**Canvas block:** 7
**Decision:** Fill missing temperature, wind and cloud cover with the average of the same calendar month, computed from training-period weather only.
**Reason:** Simple and does not use future values; test days cannot be dropped because Kaggle scores every day.
**Alternatives considered:** Interpolate from neighbouring days; drop days.
**Decided by:** Team 4

## 2026-11-29: D5 Weather code grouped
**Canvas block:** 7
**Decision:** Group the 41 WMO codes into: no notable weather / rain / snow / fog / thunderstorm; missing code = no notable weather.
**Reason:** Missing codes occur on warm, clear days (15.4 °C vs 10.9 °C; cloud 3.3 vs 5.3 octas); 41 codes are too many to learn.
**Alternatives considered:** Drop the weather code.
**Decided by:** Team 4

## 2026-11-29: D6 Extreme days kept
**Canvas block:** 7
**Decision:** Keep New Year's Eve (with its own marker) and 2014-05-05 in training.
**Reason:** New Year's Eve recurs every year; unusual real data is not removed without a known cause.
**Alternatives considered:** Remove extreme days.
**Decided by:** Team 4

## 2026-11-29: D7 All years used with a trend
**Canvas block:** 7
**Decision:** Use 2013–2018 with a year/trend variable.
**Reason:** Keeps all data while letting the model learn the ~17 % lower level from 2016 on; revisit if older years hurt validation.
**Alternatives considered:** Train only from 2016; ignore the drop.
**Decided by:** Team 4

## 2026-11-29: D8 Add holidays and school holidays
**Canvas block:** 7
**Decision:** Add Schleswig-Holstein public holidays and school holidays from an official calendar as a hand-checkable date list.
**Reason:** Allowed by block 6 and used by the manager today.
**Alternatives considered:** No holidays; install a holiday package.
**Decided by:** Team 4

## 2026-11-29: Checks C1–C7 confirmed
**Canvas block:** 8
**Decision:** Keep all seven proposed checks (see canvas block 8).
**Reason:** They protect keys, row counts, value ranges, the split and the block-6 boundary.
**Alternatives considered:** A subset.
**Decided by:** Team 4

## 2026-11-29: Leakage boundary – known at the afternoon before
**Canvas block:** 6
**Decision:** Features may use turnover up to D−2, calendar facts known ahead, and tomorrow's weather (observed weather as stand-in for the forecast).
**Reason:** Decision is made the afternoon before; the day's total turnover is not complete then.
**Alternatives considered:** Allow D−1 turnover (would require deciding after closing).
**Decided by:** Team 4

## 2026-11-29: Baseline = same weekday 364 days earlier
**Canvas block:** 4
**Decision:** Benchmark is the turnover 364 days earlier, with Kiel Week and holidays matched to last year's corresponding day. Linear regression is a second benchmark.
**Reason:** Mirrors the manager's current "same time last year" habit while keeping the weekday, which matters a lot.
**Alternatives considered:** Same calendar date last year.
**Decided by:** Team 4

## 2026-11-29: MAPE per product group as the only measure
**Canvas block:** 4
**Decision:** Success is measured with MAPE per product group.
**Reason:** Required by the course.
**Alternatives considered:** Additionally report how often and how much we forecast too low vs. too high (dropped for now).
**Decided by:** Team 4

## 2026-11-29: Operations manager as the only audience
**Canvas block:** 3
**Decision:** Results are shaped for the operations manager: forecast table per group plus short explanation.
**Reason:** Team choice.
**Alternatives considered:** Separate technical-reader and presentation formats.
**Decided by:** Team 4

## 2026-11-29: Two analysis questions
**Canvas block:** 2
**Decision:** Forecast tomorrow's turnover per group (main), and explain what drives differences between days.
**Reason:** The manager needs the number and a reason to trust it.
**Alternatives considered:** Forecast only.
**Decided by:** Team 4

## 2026-11-29: Forecast turnover, not item quantities
**Canvas block:** 1
**Decision:** We forecast turnover per product group for tomorrow. The bakery converts it into quantities to bake with its own prices.
**Reason:** The data contains only turnover, no prices or item counts. Fits the course's Kaggle setup.
**Alternatives considered:** Treat turnover as relative demand only (less useful to the client); get prices or counts from the client (not available in the course).
**Decided by:** Team 4

## 2026-11-29: Decision is made the afternoon before, once a day
**Canvas block:** 1 (sets block 6)
**Decision:** The operations manager fixes tomorrow's quantities for all six groups once a day, in the afternoon before.
**Reason:** Matches the client's question ("for tomorrow").
**Alternatives considered:** Evening before after closing (today's full sales known); early the same morning.
**Decided by:** Team 4

## 2026-11-29: Asymmetric error costs per product group (working assumption)
**Canvas block:** 4
**Decision:** Selling out is worse for bread and rolls; waste is worse for cakes and confectionery.
**Reason:** Main products drive customer visits; cakes and confectionery are expensive and perishable.
**Alternatives considered:** Treat all errors equally.
**Decided by:** Team 4 (not yet confirmed by the client)

<!--
## YYYY-MM-DD: <short title>
**Canvas block:** <number>
**Decision:** <what was decided>
**Reason:** <why>
**Alternatives considered:** <what else, and why not>
**Decided by:** <names>
-->
