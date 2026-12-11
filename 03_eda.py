"""Summarize business performance and export daily/monthly/category/region totals."""
import pandas as pd
from config import OUTPUT, ensure_directories, find_column
from forecasting import make_daily_sales

ensure_directories()
data = pd.read_csv(OUTPUT / "cleaned_sales.csv", parse_dates=["Date"])
date_col = find_column(data, ["Date", "Order Date"])
sales_col = find_column(data, ["Total Amount", "Sales"])
print("SALES EXPLORATORY DATA ANALYSIS")
print(f"\nRevenue: {data[sales_col].sum():,.2f}")
print(f"Transactions: {len(data):,}")
quantity_col = find_column(data, ["Quantity"], required=False)
profit_col = find_column(data, ["Profit"], required=False)
if quantity_col:
    print(f"Units sold: {data[quantity_col].sum():,.0f}")
if profit_col:
    print(f"Profit: {data[profit_col].sum():,.2f}")
daily = make_daily_sales(data, date_col, sales_col)
daily.to_csv(OUTPUT / "daily_sales.csv", index=False)
monthly = daily.assign(Month=daily["Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False)["Sales"].sum()
monthly.to_csv(OUTPUT / "monthly_sales.csv", index=False)
print("\nMONTHLY SALES\n", monthly.to_string(index=False))
for label, candidates, filename in [
    ("category", ["Category", "Product Category"], "category_sales.csv"),
    ("region", ["Region"], "region_sales.csv"),
]:
    column = find_column(data, candidates, required=False)
    if column:
        summary = data.groupby(column, dropna=False)[sales_col].sum().sort_values(ascending=False).rename("Sales").reset_index()
        summary.to_csv(OUTPUT / filename, index=False)
        print(f"\n{label.title()} sales\n", summary.to_string(index=False))
product = find_column(data, ["Product Name"], required=False)
if product:
    print("\nTOP 10 PRODUCTS\n", data.groupby(product)[sales_col].sum().nlargest(10).to_string())
print("\nEDA complete. Daily and monthly totals saved to output/.")
