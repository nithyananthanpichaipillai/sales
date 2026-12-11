"""Interactive Streamlit dashboard for the sales analysis and forecast."""
import joblib
import pandas as pd
import streamlit as st
from config import OUTPUT, GRAPHS, MODELS
from forecasting import recursive_forecast

st.set_page_config(page_title="Sales Forecasting Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Forecasting Dashboard")
st.caption("Historical sales analysis and an estimated 30-day forecast")
required = [OUTPUT / "cleaned_sales.csv", OUTPUT / "daily_sales.csv", OUTPUT / "next_30_days_forecast.csv", MODELS / "sales_model.joblib"]
if not all(path.exists() for path in required):
    st.error("Project outputs are missing. Run scripts 01 through 06 in order first.")
    st.stop()
data = pd.read_csv(OUTPUT / "cleaned_sales.csv")
date_col = "Date" if "Date" in data else "Order Date"
sales_col = "Total Amount" if "Total Amount" in data else "Sales"
daily = pd.read_csv(OUTPUT / "daily_sales.csv", parse_dates=["Date"])
forecast = pd.read_csv(OUTPUT / "next_30_days_forecast.csv", parse_dates=["Date"])
saved = joblib.load(MODELS / "sales_model.joblib")
cols = st.columns(4)
cols[0].metric("Total revenue", f"${data[sales_col].sum():,.2f}")
cols[1].metric("Transactions", f"{len(data):,}")
if "Quantity" in data:
    cols[2].metric("Units sold", f"{data['Quantity'].sum():,.0f}")
else:
    cols[2].metric("Daily observations", f"{len(daily):,}")
profit_col = "Profit" if "Profit" in data else None
cols[3].metric("Total profit", f"${data[profit_col].sum():,.2f}" if profit_col else "Not provided")
st.subheader("Historical daily sales")
st.line_chart(daily.set_index("Date")["Sales"])
st.subheader("Sales by month")
monthly = daily.assign(Month=daily["Date"].dt.to_period("M").astype(str)).groupby("Month")["Sales"].sum()
st.bar_chart(monthly)
for candidates, title in [(["Category", "Product Category"], "Sales by product category"), (["Region"], "Sales by region")]:
    column = next((candidate for candidate in candidates if candidate in data), None)
    if column:
        st.subheader(title)
        st.bar_chart(data.groupby(column)[sales_col].sum().sort_values(ascending=False))
st.subheader("Generated Matplotlib / Seaborn charts")
for title, name in [("Daily sales", "daily_sales.png"), ("Monthly sales", "monthly_sales.png"), ("Category sales", "category_sales.png"), ("Region sales", "region_sales.png"), ("Sales trend", "sales_trend.png")]:
    path = GRAPHS / name
    if path.exists():
        st.image(str(path), caption=title, use_container_width=True)
st.subheader("Next 30 days forecast")
st.line_chart(forecast.set_index("Date")["Predicted_Sales"])
st.metric("Forecast total", f"${forecast['Predicted_Sales'].sum():,.2f}")
st.dataframe(forecast, use_container_width=True)
st.download_button("Download forecast CSV", forecast.to_csv(index=False), "sales_forecast.csv", "text/csv")
with st.expander("Model evaluation"):
    st.write(saved["metrics"])
st.caption("Forecasts are estimates based on historical daily totals. They do not account for promotions, holidays, inventory, or market changes.")
