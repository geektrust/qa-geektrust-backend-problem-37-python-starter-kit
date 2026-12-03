import sys
from datetime import datetime

REFERENCE_DATE = datetime(2026, 1, 1)
FEE = {"web": 0.0, "app": 0.15}


# ---- EXISTING PIPELINE: read it, do not change it --------------------------

def prepare_orders(df):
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


def build_features(df):
    orders = prepare_orders(df)
    out = orders[["customer_id"]].drop_duplicates().set_index("customer_id")
    for name, feature in FEATURES.items():
        out[name] = feature(orders).reindex(out.index).astype(float)
    return out


# ---- YOUR WORK: write your two feature functions below ---------------------

# Exactly two entries: feature name -> one line on why it predicts churn.
RATIONALE = {}


# This is the driver code. Don't change it!!!
def main():
    import pandas as pd

    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_input.csv"
    df = pd.read_csv(path, parse_dates=["order_date"])
    print("RATIONALE:", RATIONALE)
    print(build_features(df).to_string())


if __name__ == "__main__":
    main()
