"""Create five publication-ready sales charts with Matplotlib and Seaborn."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from config import OUTPUT, GRAPHS, ensure_directories, find_column

ensure_directories()
sns.set_theme(style="whitegrid", palette="deep")
daily = pd.read_csv(OUTPUT / "daily_sales.csv", parse_dates=["Date"])
monthly = pd.read_csv(OUTPUT / "monthly_sales.csv")

def save(name):
    plt.tight_layout()
    plt.savefig(GRAPHS / name, dpi=180, bbox_inches="tight")
    plt.close()

plt.figure(figsize=(12, 5))
sns.lineplot(data=daily, x="Date", y="Sales", linewidth=1.2)
plt.title("Daily Sales")
plt.xlabel("Date")
plt.ylabel("Sales amount")
save("daily_sales.png")

plt.figure(figsize=(12, 5))
sns.lineplot(data=monthly, x="Month", y="Sales", marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales amount")
plt.xticks(rotation=45)
save("monthly_sales.png")

cleaned = pd.read_csv(OUTPUT / "cleaned_sales.csv")
sales_col = find_column(cleaned, ["Total Amount", "Sales"])
for candidates, title, filename in [
    (["Category", "Product Category"], "Sales by Product Category", "category_sales.png"),
    (["Region"], "Sales by Region", "region_sales.png"),
]:
    col = find_column(cleaned, candidates, required=False)
    if col:
        summary = cleaned.groupby(col, as_index=False)[sales_col].sum().sort_values(sales_col, ascending=False)
        plt.figure(figsize=(9, 5))
        sns.barplot(data=summary, x=col, y=sales_col, color=sns.color_palette()[0])
        plt.title(title)
        plt.xlabel(col)
        plt.ylabel("Sales amount")
        plt.xticks(rotation=20, ha="right")
        save(filename)
    else:
        print(f"Skipping {filename}: source data has no {candidates[0]} column.")

plt.figure(figsize=(12, 5))
trend = daily.assign(Rolling_30=daily["Sales"].rolling(30, min_periods=1).mean())
sns.lineplot(data=trend, x="Date", y="Rolling_30", color="darkorange")
plt.title("30-Day Rolling Sales Trend")
plt.xlabel("Date")
plt.ylabel("30-day average daily sales")
save("sales_trend.png")
print("Charts saved in", GRAPHS)
