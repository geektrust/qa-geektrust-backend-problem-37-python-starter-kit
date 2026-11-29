import sys

import numpy as np
import pandas as pd

REFERENCE_DATE = pd.Timestamp("2026-01-01")
FEE = {"web": 0.0, "app": 0.15}


# ---------------------------------------------------------------------------
# EXISTING PIPELINE (already in production). Read it, but do not change it.
# ---------------------------------------------------------------------------

def prepare_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df with three helper columns added:
    days_ago     - whole days from order_date to REFERENCE_DATE
    net_spend    - amount * (1 - fee), fee by channel
    is_returned  - True where returned == "Y"
    Returned rows are kept: each feature decides whether to ignore them.
    """
    orders = df.copy()
    orders["days_ago"] = (REFERENCE_DATE - orders["order_date"].dt.normalize()).dt.days
    orders["net_spend"] = orders["amount"] * (1 - orders["channel"].map(FEE))
    orders["is_returned"] = orders["returned"] == "Y"
    return orders


# Registry of customer features. A feature is a function that takes the prepared
# orders and returns a pandas Series indexed by customer_id. The pipeline below
# reindexes every Series to all customers, so a customer a Series does not
# mention becomes NaN. Register a feature under its pool name, for example:
#
#     def order_count(orders):
#         return orders[~orders["is_returned"]].groupby("customer_id").size()
#
#     FEATURES["order_count"] = order_count
FEATURES = {}


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    orders = prepare_orders(df)
    customers = pd.Index(orders["customer_id"].unique(), name="customer_id")
    out = pd.DataFrame(index=customers)
    for name, feature in FEATURES.items():
        out[name] = feature(orders).reindex(customers).astype(float)
    return out


# ---------------------------------------------------------------------------
# YOUR WORK: add your two feature functions, register them in FEATURES under
# their pool names, and fill in RATIONALE. Write them below this line.
# ---------------------------------------------------------------------------

# Pool: avg_order_value, spend_trend, gap_ratio, return_rate, app_share, tenure_days
#
# Exactly two entries: feature name -> one line saying why it is predictive of churn.
RATIONALE = {}


# This is the driver code. Don't change it!!!
def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_input.csv"
    df = pd.read_csv(path, parse_dates=["order_date"])
    print("RATIONALE:", RATIONALE)
    print(build_features(df).to_string())


if __name__ == "__main__":
    main()
