import io
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import RATIONALE, build_features  # noqa: E402

SAMPLE = """customer_id,order_date,channel,amount,returned
C1,2025-10-01,web,100,N
C1,2025-11-01,app,100,N
C1,2025-12-01,web,100,N
C1,2025-12-15,web,40,Y
C2,2025-06-01,web,80,N
C3,2025-12-30,app,100,Y
C4,2025-09-01,app,100,N
C4,2025-12-31,app,300,N
C5,2025-12-20,web,50,N
C5,2025-12-20,web,70,N
"""


def test_rationale_has_two_entries():
    assert len(RATIONALE) == 2


def test_output_has_one_row_per_customer_and_one_column_per_feature():
    df = pd.read_csv(io.StringIO(SAMPLE), parse_dates=["order_date"])
    out = build_features(df)
    assert out.index.name == "customer_id"
    assert set(out.index) == set(df["customer_id"])
    assert set(out.columns) == set(RATIONALE)
