"""Checks for the holiday date lists in data/ (decision D8).

Run all checks with:  uv run pytest checks/
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"


def test_school_holidays_valid_and_non_overlapping():
    sh = pd.read_csv(DATA / "school_holidays_sh.csv", parse_dates=["start", "end"])
    assert (sh["start"] <= sh["end"]).all()
    sh = sh.sort_values("start")
    assert (sh["start"].iloc[1:].values > sh["end"].iloc[:-1].values).all()
    # covers training period and Kaggle test year
    assert sh["start"].min() <= pd.Timestamp("2012-01-01")
    assert sh["end"].max() >= pd.Timestamp("2019-07-31")


def test_public_holidays_unique_and_complete():
    ph = pd.read_csv(DATA / "public_holidays_sh.csv", parse_dates=["date"])
    assert ph["date"].is_unique
    per_year = ph.groupby(ph["date"].dt.year).size()
    assert per_year.loc[2012:2016].eq(9).all()
    assert per_year.loc[2017:2019].eq(10).all()
