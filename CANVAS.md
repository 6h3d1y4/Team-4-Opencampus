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

### 6. Known in advance 👤
<!-- What information is available at the moment the result is needed? Everything else is leakage. -->
**Moment of decision:** afternoon of the day before the forecast day (day D−1).
**Allowed:** turnover up to and including D−2 (today's total is incomplete in the afternoon); calendar facts known well ahead (weekday, public holidays, school holidays, Kiel Week dates); the weather forecast for D.
**Not allowed:** turnover of D−1 or D; anything computed from them.
**Known limit:** only observed weather exists; we use it as a stand-in for the forecast, so results will look somewhat better than in real use.

### 7. Data decisions 👤
<!-- Joins, missing values, encodings, exclusions, each with a reason. Link the entries in DECISIONS.md. -->

### 8. Checks 🤖
<!-- Checkpoints and the invariants that must hold at each (row counts, keys, date ranges, IDs, baseline). Link checks/. -->

---

## Evidence and action

### 9. Experiments 🤖
<!-- Experiment cards and their status; best result so far vs. baseline. Link experiments/LOG.md. -->

### 10. Findings 🤖
<!-- What we learned, how sure we are, and what the data cannot tell. -->

### 11. Recommendation 👤
<!-- What the decision-maker should do, under which conditions. Signed off by the team. -->

---

## Open questions
<!-- Parking lot. Each item names who resolves it. -->
- **What MAPE counts as "good enough" to act on?** Team, after the baseline is computed.
- **How do we act on the error-cost preferences (block 4) when MAPE treats too high and too low the same?** Team; only MAPE is measured for now.
- **Do the error-cost preferences match the client's view?** Confirm with the operations manager.
- **Technical reader:** the team chose only the manager as audience; the course still receives notebooks, Kaggle score and presentation. Team to decide whether that needs its own block-3 entry.

## Decision log
See `DECISIONS.md`.
