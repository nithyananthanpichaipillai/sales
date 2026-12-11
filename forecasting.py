"""Reusable feature generation and recursive forecasting routines."""
import numpy as np
import pandas as pd

FEATURES = [
    "day", "month", "dayofweek", "dayofyear", "year",
    "lag_1", "lag_7", "lag_14", "lag_28", "rolling_mean_7", "rolling_mean_28",
]


def make_daily_sales(frame, date_column, sales_column):
    daily = frame.groupby(frame[date_column].dt.normalize())[sales_column].sum()
    calendar = pd.date_range(daily.index.min(), daily.index.max(), freq="D")
    return daily.reindex(calendar, fill_value=0).rename_axis("Date").rename("Sales").reset_index()


def feature_row(date, history):
    if len(history) < 28:
        raise ValueError("At least 28 days of history are required for forecasting.")
    return {
        "day": date.day,
        "month": date.month,
        "dayofweek": date.dayofweek,
        "dayofyear": date.dayofyear,
        "year": date.year,
        "lag_1": history[-1],
        "lag_7": history[-7],
        "lag_14": history[-14],
        "lag_28": history[-28],
        "rolling_mean_7": float(np.mean(history[-7:])),
        "rolling_mean_28": float(np.mean(history[-28:])),
    }


def make_training_data(daily):
    values = daily["Sales"].astype(float).to_numpy()
    dates = pd.to_datetime(daily["Date"])
    rows, targets, target_dates = [], [], []
    for index in range(28, len(daily)):
        rows.append(feature_row(dates.iloc[index], values[:index].tolist()))
        targets.append(values[index])
        target_dates.append(dates.iloc[index])
    return pd.DataFrame(rows, columns=FEATURES), np.asarray(targets), pd.DatetimeIndex(target_dates)


def recursive_forecast(model, daily, days=30):
    history = daily["Sales"].astype(float).tolist()
    last_date = pd.to_datetime(daily["Date"]).max()
    records = []
    for offset in range(1, days + 1):
        date = last_date + pd.Timedelta(days=offset)
        row = pd.DataFrame([feature_row(date, history)], columns=FEATURES)
        prediction = max(0.0, float(model.predict(row)[0]))
        records.append({"Date": date, "Predicted_Sales": round(prediction, 2)})
        history.append(prediction)
    return pd.DataFrame(records)
