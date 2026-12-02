import pandas as pd
import numpy as np
from pathlib import Path

raw_path = Path("data/raw/ecommerce_data.csv")
df = pd.read_csv(raw_path, encoding="utf-8-sig")

df = df.dropna(subset=["CustomerID"]).copy()
df["CustomerID"] = df["CustomerID"].astype(int).astype(str)
df = df.drop_duplicates()
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["TotalSpend"] = df["Quantity"] * df["UnitPrice"]

snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda x: (snapshot_date - x.max()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("TotalSpend", "sum")
).reset_index()

rfm["Monetary"] = rfm["Monetary"].round(2)
rfm["R_Score"] = pd.qcut(rfm["Recency"], q=5, labels=[5, 4, 3, 2, 1]).astype(int)
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5]).astype(int)

def assign_segment(row):
    r, f = row["R_Score"], row["F_Score"]
    if r >= 4 and f >= 4:
        return "Champions"
    elif r >= 3 and f >= 3:
        return "Loyal Customers"
    elif r >= 4 and f <= 2:
        return "New / Promising"
    elif r == 3 and f <= 2:
        return "Needs Attention"
    elif r <= 2 and f >= 3:
        return "At-Risk"
    else:
        return "Hibernating / Lost"

rfm["Segment"] = rfm.apply(assign_segment, axis=1)

processed_dir = Path("data/processed")
processed_dir.mkdir(parents=True, exist_ok=True)
df.to_csv(processed_dir / "cleaned_transactions.csv", index=False)
rfm.to_csv(processed_dir / "customer_rfm_segments.csv", index=False)
print("Done! Files saved in data/processed/")