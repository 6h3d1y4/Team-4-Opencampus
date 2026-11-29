"""Checks C2, C5, C6, C7 on the prepared training table.

The table is written by 0_DataPreparation/data_preparation.ipynb.
Run all checks with:  uv run pytest checks/
"""

from pathlib import Path

import pandas as pd
import pytest

PREPARED = Path(__file__).resolve().parent.parent / "data" / "prepared" / "train_prepared.csv"
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


@pytest.fixture(scope="module")
def train():
    assert PREPARED.exists(), "run 0_DataPreparation/data_preparation.ipynb first"
    return pd.read_csv(PREPARED, parse_dates=["date", "ref_date"])


def test_c2_same_rows_as_sales(train):
    # independent source: the course README documents 9,334 sales rows
    assert len(train) == 9334
    assert not train.duplicated(["date", "product_group"]).any()


def test_c5_no_test_year_in_training(train):
    assert train["date"].max() <= pd.Timestamp("2018-07-31")


def test_c6_turnover_feature_is_from_a_year_back(train):
    gap = (train["date"] - train["ref_date"]).dt.days
    assert gap.min() >= 2
    assert gap.between(350, 400).all()


def test_c7_no_missing_weather(train):
    assert train[["temperature", "cloud_cover", "wind_speed", "weather_category", "temperature_band"]].notna().all().all()


def test_weekday_matches_date(train):
    assert (train["weekday"] == train["date"].dt.day_name()).all()
    assert (train["weekday_num"] == train["weekday"].map(WEEKDAYS.index)).all()
