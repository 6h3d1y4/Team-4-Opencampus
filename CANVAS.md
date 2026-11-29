# Agentic Data Science Canvas

**Project:** Bakery sales forecast (Team 4, opencampus.sh)
**Team:** Alina, Rohan, Sailan, Veronique
**Version:** 2026-11-24

> Owners: 👤 human decides · 🤖 agent drafts, human approves.
> Keep each block short. Details go in linked files; decisions go in `DECISIONS.md`.

---

## Problem

### 1. Decision 👤
<!-- Who decides what, when and how often? What happens today without this analysis? -->
**Client question (2026-11-29):** "How much of each product group should we bake for tomorrow?"
**Decision-maker:** the bakery's operations manager (client).
**Decision:** once a day, in the **afternoon before**, the operations manager fixes how much of each of the six product groups to bake for the next day (all groups together, one branch).
**Output:** a turnover forecast per product group for tomorrow; the bakery converts it into item quantities with its own prices (we have no prices or quantities).
**Today, without the analysis:** gut feeling + the weather + turnover at the same time last year, distinguishing festival season (e.g. Kiel Week) and holidays.

### 2. Questions 👤
<!-- The analysis questions that would change the decision. For each: what the data can answer, and what it cannot. -->
**Q-a (main):** What turnover will each of the six product groups have tomorrow?
**Q-b:** What drives the differences between days (weekday, season, holidays, Kiel Week, weather), so the manager sees why tomorrow is high or low?
**Hypotheses chosen by the team (2026-11-29):** H2 stocking up before closed days · H3 school holidays lower bread/rolls · H4 Kiel Week raises rolls/croissants, not confectionery · H6 warm, dry days sell more · H8 a model beats "same day last year" for the main groups, not for seasonal bread.
**The data cannot answer:** true demand on sold-out days (only sales are recorded); item counts or waste; reliable Kiel Week or seasonal-bread effects (only 5 Kiel Weeks, 5 seasons); school holidays and other events (not in the data, would need external sources).

### 3. Audiences 👤
<!-- Who receives which result, in which form? At least: the decision-maker and the technical reader. -->
**Operations manager (only audience chosen by the team):** tomorrow's turnover forecast per product group, plus a short plain-language note on what drives it.

### 4. Success 👤
<!-- Metric(s), the baseline to beat, what is good enough to act on. Which errors are worse than others? -->
**Metric:** MAPE (mean absolute percentage error) per product group, on the course's Kaggle test year (01.08.2018–31.07.2019).
**Baseline to beat:** "same time last year" = turnover of the same product group 364 days earlier (same weekday); for Kiel Week and holidays, last year's corresponding day. The course's linear regression is a second benchmark.
**Good enough to act on:** not set yet; decide after the baseline's MAPE is known (see Open questions).
**Error costs (team assumption, 2026-11-29):** for bread (1) and rolls (2), forecasting too low (selling out) is worse than too high. For cakes (5) and confectionery (4), forecasting too high (waste) is worse. Croissants (3) and seasonal bread (6): no preference stated yet.

---

## Data and method

### 5. Data 🤖
<!-- Sources, unit of observation, period covered, keys, known gaps. Link the data fact sheet. -->
**Sources:** sales (9,334 rows, one row = product group × day, 2013-07-01 – 2018-07-31), weather (one row = day, 2012 – 2019-08-01), Kiel Week (9 days per year, 2012–2019). Joined on `Datum`; joins keep 9,334 rows.
**Key:** `id` = `YYMMDD` + group, unique. No missing values in sales; missing *rows* instead: 38 days without any sales, confectionery absent on 53 days.
**Gaps:** weather missing on 3 sales days and 13 test-year days; weather code missing on 26 % of days, not at random; cloud cover missing 10 days (Oct–Nov 2017).
**Watch:** New Year's Eve cakes ~6× normal; one-off spike on 2014-05-05; turnover level ~17 % lower from 2016 on than in 2014.
**Added (D8):** SH public holidays and school holidays 2012 – summer 2019 in `data/` (sources in `data/README.md`). The shop is closed on some holidays (New Year, Good Friday, Christmas) but open on others (Easter Monday, Ascension, 3 Oct).
Details: [docs/data-fact-sheet.md](docs/data-fact-sheet.md).

### 6. Known in advance 👤
<!-- What information is available at the moment the result is needed? Everything else is leakage. -->
**Moment of decision:** afternoon of the day before the forecast day (day D−1).
**Allowed:** turnover up to and including D−2 (today's total is incomplete in the afternoon); calendar facts known well ahead (weekday, public holidays, school holidays, Kiel Week dates); the weather forecast for D.
**Not allowed:** turnover of D−1 or D; anything computed from them.
**Narrowed for modelling (P1, 2026-11-29):** the only turnover-based variable is the turnover of a comparable day about one year earlier, because recent turnover does not exist for the Kaggle test year.
**Known limit:** only observed weather exists; we use it as a stand-in for the forecast, so results will look somewhat better than in real use.

### 7. Data decisions 👤
<!-- Joins, missing values, encodings, exclusions, each with a reason. Link the entries in DECISIONS.md. -->
All decided 2026-11-29, details in `DECISIONS.md`:
- **D1 Days without any sales (38):** treated as closed; excluded from training, not forecast.
- **D2 Confectionery missing (53 days):** rows left out, not filled with 0.
- **D3 Seasonal bread:** trained and forecast only in season (late Oct – early Jan).
- **D4 Missing weather values:** filled with the average of that calendar month, computed from training-period weather only.
- **D5 Weather code:** grouped into a few categories (no notable weather / rain / snow / fog / thunderstorm); missing = no notable weather.
- **D6 Extreme days:** kept; New Year's Eve gets its own marker; 2014-05-05 kept (cause open).
- **D7 Level drop 2014→2016:** all years used, with a year/trend variable.
- **D8 Holidays:** Schleswig-Holstein public and school holidays added from an official calendar as a hand-checkable date list (source listed in `AGENTS.md`).

### 8. Checks 🤖
<!-- Checkpoints and the invariants that must hold at each (row counts, keys, date ranges, IDs, baseline). Link checks/. -->
Confirmed 2026-11-29; run with `uv run pytest checks/` (see `checks/`):
- **C1** Sales: one row per date × product group; `id` matches date + group.
- **C2** Joining weather and Kiel Week keeps the row count (9,334 for training).
- **C3** Turnover never missing and > 0; product group always 1–6.
- **C4** Seasonal bread only in October – January.
- **C5** Training data ends 2018-07-31; no test-year dates in training.
- **C6** Every turnover-based feature uses data from D−2 or earlier.
- **C7** After filling, no weather value is missing on any training or test day.
Implemented: C1–C4 on the raw data; C2, C5, C6, C7 on the prepared table (`checks/test_prepared.py`) and as assert cells in `0_DataPreparation/data_preparation.ipynb`. C7 for the test year follows when `data/test.csv` is available.

---

## Evidence and action

### 9. Experiments 🤖
<!-- Experiment cards and their status; best result so far vs. baseline. Link experiments/LOG.md. -->

### 10. Findings 🤖
<!-- What we learned, how sure we are, and what the data cannot tell. -->
First descriptive answers (2026-11-29, `1_DatasetCharacteristics/first_hypotheses.ipynb`; index = turnover / normal days of same group, weekday, month, year; not yet validated):
- **H2 supported:** day before a closed holiday: bread x2.3, rolls x1.6, cakes x1.4 (19 of 20 days above normal); not confectionery.
- **H3 rejected, opposite direction:** school holidays *raise* rolls (+21 %) and croissants (+25 %); summer +28 % / +41 %. Possibly tourists. Variable kept.
- **H4 mostly supported:** Kiel Week raises rolls and croissants in all 5 years (+14 to +31 %); confectionery also up in 4 of 5 years (not as expected). Only 5 cases.
- **H6 weak:** within the same month weather moves turnover by a few % only; hot days +7-8 % for rolls/croissants; rain about -1 to -2 %.
- **H8 open:** model step.
Manager deliverable: [docs/fact-sheet-for-manager.md](docs/fact-sheet-for-manager.md).

### 11. Recommendation 👤
<!-- What the decision-maker should do, under which conditions. Signed off by the team. -->

---

## Open questions
<!-- Parking lot. Each item names who resolves it. -->
- **Why are there no sales on some ordinary days** (e.g. 2014-05-03/04, 2016-07-07, 2016-08-14/15, 2017-07-04, 2017-10-23)? Closed for renovation, data gap? Team / client.
- **Kaggle test file:** someone downloads `test.csv` from Kaggle into `data/` so the test rows can be prepared. Team.
- **Rows without `turnover_last_year`** (2,001 of 9,334, mostly the first year): drop, fill, or let the model handle them? Team, in the baseline step.
- **Weather-code grouping and temperature bands** (cut-offs 5/15/25 °C) were proposed by the agent: team to review in the notebook.
- **What happened on 2014-05-05** (rolls, cakes, croissants far above normal)? Team / client.
- **What MAPE counts as "good enough" to act on?** Team, after the baseline is computed.
- **How do we act on the error-cost preferences (block 4) when MAPE treats too high and too low the same?** Team; only MAPE is measured for now.
- **Do the error-cost preferences match the client's view?** Confirm with the operations manager.
- **Technical reader:** the team chose only the manager as audience; the course still receives notebooks, Kaggle score and presentation. Team to decide whether that needs its own block-3 entry.

## Decision log
See `DECISIONS.md`.
