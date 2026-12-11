"""Validate and clean source data; save a normalized dataset."""
import pandas as pd
from config import DATASET, OUTPUT, ensure_directories, find_column

ensure_directories()
data = pd.read_csv(DATASET)
date_col = find_column(data, ["Date", "Order Date"])
sales_col = find_column(data, ["Total Amount", "Sales"])
print("SALES DATA CLEANING\nRows before cleaning:", len(data))
data = data.loc[:, ~data.columns.astype(str).str.match(r"^Unnamed")].copy()
data[date_col] = pd.to_datetime(data[date_col], errors="coerce")
data[sales_col] = pd.to_numeric(data[sales_col], errors="coerce")
before = len(data)
data = data.drop_duplicates().dropna(subset=[date_col, sales_col])
data = data.loc[data[sales_col] >= 0].sort_values(date_col).reset_index(drop=True)
if data.empty:
    raise ValueError("No valid nonnegative sales rows remain after cleaning.")
data.to_csv(OUTPUT / "cleaned_sales.csv", index=False)
print(f"Rows after cleaning: {len(data)} (removed {before - len(data)})")
print("Saved:", OUTPUT / "cleaned_sales.csv")
