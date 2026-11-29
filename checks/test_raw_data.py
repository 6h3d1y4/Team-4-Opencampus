"""Checks C1-C4 on the raw course data (see CANVAS.md block 8).

Run all checks with:  uv run pytest checks/
C5-C7 follow once the prepared dataset and features exist.
"""

import pandas as pd
import pytest

BASE_URL = "https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/"


@pytest.fixture(scope="module")
def sales():
    return pd.read_csv(BASE_URL + "umsatzdaten_gekuerzt.csv", parse_dates=["Datum"])


@pytest.fixture(scope="module")
def weather():
    return pd.read_csv(BASE_URL + "wetter.csv", parse_dates=["Datum"])


@pytest.fixture(scope="module")
def kiel_week():
    return pd.read_csv(BASE_URL + "kiwo.csv", parse_dates=["Datum"])


def test_c1_one_row_per_date_and_group(sales):
    assert not sales.duplicated(["Datum", "Warengruppe"]).any()
    expected_id = (sales["Datum"].dt.strftime("%y%m%d") + sales["Warengruppe"].astype(str)).astype(int)
    assert (expected_id == sales["id"]).all()


def test_c2_joins_keep_row_count(sales, weather, kiel_week):
    data = sales.merge(weather, on="Datum", how="left").merge(kiel_week, on="Datum", how="left")
    assert len(data) == len(sales) == 9334


def test_c3_turnover_and_groups_valid(sales):
    assert sales["Umsatz"].notna().all()
    assert (sales["Umsatz"] > 0).all()
    assert sales["Warengruppe"].isin(range(1, 7)).all()


def test_c4_seasonal_bread_only_oct_to_jan(sales):
    months = sales.loc[sales["Warengruppe"] == 6, "Datum"].dt.month
    assert months.isin([10, 11, 12, 1]).all()
