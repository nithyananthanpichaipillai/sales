"""Inspect the source retail sales data."""
import pandas as pd
from config import DATASET, find_column

print("SALES DATA UNDERSTANDING")
if not DATASET.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET}")
data = pd.read_csv(DATASET)
date_col = find_column(data, ["Date", "Order Date"])
sales_col = find_column(data, ["Total Amount", "Sales"])
data[date_col] = pd.to_datetime(data[date_col], errors="coerce")
data[sales_col] = pd.to_numeric(data[sales_col], errors="coerce")
print("\nFIRST FIVE RECORDS\n", data.head().to_string(index=False))
print("\nLAST FIVE RECORDS\n", data.tail().to_string(index=False))
print("\nSHAPE:", data.shape)
print("\nCOLUMNS:", data.columns.tolist())
print("\nDATA TYPES:\n", data.dtypes)
print("\nMISSING VALUES:\n", data.isna().sum())
print("\nDUPLICATE ROWS:", data.duplicated().sum())
print("\nDATE RANGE:", data[date_col].min(), "to", data[date_col].max())
print("\nSALES SUMMARY:\n", data[sales_col].describe())
print("\nDATA UNDERSTANDING COMPLETED")
