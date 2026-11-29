# Data Preparation

Notebook: [`data_preparation.ipynb`](data_preparation.ipynb). Run it top to bottom; it writes `data/prepared/train_prepared.csv` (and `test_prepared.csv` once the Kaggle `data/test.csv` is present).

**Result:** one row per product group and day with sales, 9,334 training rows, 25 columns: the target `turnover` plus

| Variables | Content |
|---|---|
| Calendar | `weekday` (Monday–Sunday), `weekday_num` (0 = Monday), `is_weekend`, `month`, `day_of_year`, `year` (trend) |
| Holidays and events | `public_holiday`, `school_holiday` (Schleswig-Holstein), `kiel_week`, `new_years_eve`, `day_before_closed_holiday` |
| Weather | `temperature`, `cloud_cover`, `wind_speed` (gaps filled with the training-period monthly average), `weather_category` (5 groups of the WMO code), `temperature_band` (cold/mild/warm/hot) |
| Last year | `ref_date` (comparable day one year earlier), `turnover_last_year` (same group on that day; also the baseline) |

Data decisions D1–D8 and P1 are in [`DECISIONS.md`](../DECISIONS.md). Checks: `uv run pytest checks/` (from the repository root).
