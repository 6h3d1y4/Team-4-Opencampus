# Decisions

Newest first. One entry per decision taken at a stop point.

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
