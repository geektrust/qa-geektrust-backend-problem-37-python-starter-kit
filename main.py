import sys

import pandas as pd

REFERENCE_DATE = pd.Timestamp("2026-01-01")
FEE = {"web": 0.0, "app": 0.15}


# ---- EXISTING PIPELINE: read it, do not change it --------------------------

def prepare_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Copy of df plus: days_ago, net_spend (after fee), is_returned.
    Returned rows are kept; each feature decides whether to ignore them."""
    orders = df.copy()
    orders["days_ago"] = (REFERENCE_DATE - orders["order_date"].dt.normalize()).dt.days
    orders["net_spend"] = orders["amount"] * (1 - orders["channel"].map(FEE))
    orders["is_returned"] = orders["returned"] == "Y"
    return orders


# A feature is a function: prepared orders -> Series indexed by customer_id.
# Customers missing from the Series become NaN. Register it by feature name:
#     FEATURES["order_count"] = order_count
FEATURES = {}


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    orders = prepare_orders(df)
    customers = pd.Index(orders["customer_id"].unique(), name="customer_id")
    out = pd.DataFrame(index=customers)
    for name, feature in FEATURES.items():
        out[name] = feature(orders).reindex(customers).astype(float)
    return out


# ---- YOUR WORK: write your two feature functions below ---------------------

# Exactly two entries: feature name -> one line on why it predicts churn.
RATIONALE = {}


# This is the driver code. Don't change it!!!
def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_input.csv"
    df = pd.read_csv(path, parse_dates=["order_date"])
    print("RATIONALE:", RATIONALE)
    print(build_features(df).to_string())


if __name__ == "__main__":
    main()
