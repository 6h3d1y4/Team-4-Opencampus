"""First check: the main dataset (bakery sales) can be loaded.

Run all checks with:  uv run pytest checks/
Add more checks here as the team decides on invariants (canvas block 8).
"""

import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/opencampus-sh/intro-to-data-science-and-ml/main/data/bakery/"


def test_sales_data_loads():
    sales = pd.read_csv(BASE_URL + "umsatzdaten_gekuerzt.csv")
    assert len(sales) > 0
    assert {"id", "Datum", "Warengruppe", "Umsatz"} <= set(sales.columns)
