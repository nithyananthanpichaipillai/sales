"""Generate and save a recursive 30-day sales forecast."""
import joblib
import pandas as pd
from config import OUTPUT, MODELS, ensure_directories
from forecasting import recursive_forecast

ensure_directories()
daily = pd.read_csv(OUTPUT / "daily_sales.csv", parse_dates=["Date"])
saved = joblib.load(MODELS / "sales_model.joblib")
forecast = recursive_forecast(saved["model"], daily, 30)
forecast.to_csv(OUTPUT / "next_30_days_forecast.csv", index=False)
print("NEXT 30 DAYS SALES FORECAST\n", forecast.to_string(index=False))
print(f"\nTotal predicted sales: {forecast['Predicted_Sales'].sum():,.2f}")
print("Saved:", OUTPUT / "next_30_days_forecast.csv")
