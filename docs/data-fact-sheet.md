# Data fact sheet

Profiled on 2026-11-29 from the course files at
`https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/`.
Origin: meteolytix GmbH (Kiel), provided for the opencampus.sh course; see the [dataset documentation](https://github.com/opencampus-sh/intro-to-data-science-and-ml/blob/main/data/bakery/README.md). License not stated.
All numbers below come from running the code, not from the documentation.

## 1. Sales – `umsatzdaten_gekuerzt.csv`

- **Shape / grain:** 9,334 rows × 4 columns. One row = one product group on one day, **only for days with sales**.
- **Keys:** `id` is unique; (`Datum`, `Warengruppe`) is unique; `id` always equals `YYMMDD` + group. No duplicates.
- **Time coverage:** 2013-07-01 to 2018-07-31 = 1,857 calendar days; 1,819 days have rows; **38 days have no row at all**.
  - Mostly holidays (25/26 Dec, 1 Jan, Good Friday, 1 May, Whit Monday 2018-05-21, Reformation Day 2017-10-31), but also some ordinary days: 2013-12-28, 2014-05-03/04, 2014-08-17, 2016-03-24, 2016-07-07, 2016-07-18, 2016-08-14/15, 2016-12-17, 2017-07-04, 2017-10-23.
- **Rows per day:** 5 rows on 1,506 days, 6 on 276 days (seasonal bread in season), 4 on 37 days (confectionery missing).
- **Missing values:** none in any column. Missing *rows* instead:
  - **Confectionery (4):** no row on 53 days. Concentrated in the early years (2013: 16, 2014: 23, 2015: 10, 2016: 4, 2017–18: 0) and around Christmas/New Year (13 of 53 in 13–31 Dec). Not spread at random.
  - **Seasonal bread (6):** 292 days in 5 seasons. Start varies 24 Oct – 3 Nov, end varies 27 Dec – 6 Jan (2013: 65 days, 2014: 66, 2015: 53, 2016: 52, 2017: 56).
- **Ranges (turnover):** all values > 0.

  | Group | Days | Median | 1 % | 99 % | Max |
  |---|---|---|---|---|---|
  | 1 Bread | 1,819 | 120.1 | 43.4 | 234.2 | 416.8 |
  | 2 Rolls | 1,819 | 370.8 | 204.2 | 773.3 | 1,203.4 |
  | 3 Croissants | 1,819 | 142.8 | 63.0 | 382.3 | 565.9 |
  | 4 Confectionery | 1,766 | 80.0 | 38.7 | 213.2 | 430.5 |
  | 5 Cakes | 1,819 | 266.0 | 156.5 | 469.4 | 1,879.5 |
  | 6 Seasonal bread | 292 | 62.9 | 16.8 | 155.0 | 172.9 |

- **Extreme values** (above Q3 + 3·IQR within the group): 46 rows. The largest are **cakes on New Year's Eve every year** (1,432–1,879, about 6× the median) and **2014-05-05 (a Monday)**: rolls 1,203, cakes 749, croissants 566, all far above normal, cause unknown.
- **Level over time:** mean total turnover per open day 2013 (Jul–Dec) 1,178 · 2014 1,188 · 2015 1,049 · 2016 989 · 2017 990 · 2018 (Jan–Jul) 1,005. A drop of about 17 % from 2014 to 2016, flat since.
- **Weekday:** mean total turnover Sat 1,235 and Sun 1,272 vs. 957–1,008 on Mon–Fri.

## 2. Weather – `wetter.csv`

- **Shape / grain:** 2,601 rows × 5 columns; one row = one day. `Datum` is unique.
- **Time coverage:** 2012-01-01 to 2019-08-01. 169 calendar days have no row (2012: 33, 2013: 120, 2016: 1, 2017: 2, 2018: 12, 2019: 1).
  - Inside the sales period: **3 days** (2016-12-11, 2017-10-04, 2017-10-05).
  - Inside the Kaggle test year (2018-08-01 – 2019-07-31): **13 days** (8, 9, 15–20 Sep 2018; 13, 14, 20, 21 Oct 2018; 4 Apr 2019).
- **Ranges:** temperature −10.3 to 32.7 °C; cloud cover 0–8 octas; wind 3–35 m/s; weather code 0–95 (41 distinct codes; most frequent 61 slight rain 594×, 21 rain in past hour 260×, 0 = 212×). All plausible.
- **Missing values:**
  - `Bewoelkung` (cloud cover): 10 days, one consecutive block 2017-10-30 – 2017-11-08.
  - `Wettercode`: 669 of 2,601 days (26 %). **Not random:** more often missing in summer (May–Jul ≈ 90 per month vs. 22–28 in Dec–Feb), on warmer days (mean 15.4 °C vs. 10.9 °C) and clearer days (cloud 3.3 vs. 5.3 octas). Consistent with "no notable weather reported".
- **Observed, not forecast:** every value is the measured weather of that day (see canvas block 6).

## 3. Kiel Week – `kiwo.csv`

- **Shape / grain:** 72 rows × 2 columns; one row = one Kiel Week day; `KielerWoche` is always 1. Dates unique.
- **Coverage:** 2012–2019, exactly 9 consecutive days each year (Saturday to Sunday in mid/late June). Five Kiel Weeks fall into the sales period (2014–2018; Kiel Week 2013 was 22–30 June, before the data starts). All Kiel Week days in the sales period have sales rows.
- **Mean turnover, Kiel Week vs. other days:** bread 136 vs. 122, rolls 539 vs. 399, croissants 223 vs. 162, confectionery 81 vs. 88, cakes 316 vs. 276. Not adjusted for weekday or season; rests on only 5 Kiel Weeks.

## 4. Joins

- Sales ← weather (left join on `Datum`): 99.84 % of sales dates match; **16 sales rows (3 dates) get no weather**. Row count unchanged: 9,334.
- Sales ← Kiel Week (left join on `Datum`): non-Kiel-Week days come back empty and must be set to 0. Row count unchanged: 9,334.
- No duplicate keys on either side, so neither join can multiply rows.

## 5. Added data

Schleswig-Holstein public holidays and school holidays, see [`data/README.md`](../data/README.md). Inside the sales period the shop has no sales on New Year, Good Friday, 25/26 Dec and 31 Oct 2017 (each 0 of 5 / 0 of 1), and on 4 of 5 Labour Days; it has sales on all 5 Easter Mondays, Ascension Days and German Unity Days and on 4 of 5 Whit Mondays.

## 6. Not in the data

Prices, item counts, waste, sold-out days, promotions, other events.
