"""Train and chronologically evaluate a Random Forest forecasting model."""
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from config import OUTPUT, MODELS, ensure_directories
from forecasting import FEATURES, make_training_data

ensure_directories()
daily = pd.read_csv(OUTPUT / "daily_sales.csv", parse_dates=["Date"])
X, y, dates = make_training_data(daily)
if len(y) < 60:
    raise ValueError(f"Need at least 88 daily observations; found {len(daily)}.")
split = max(1, int(len(y) * 0.8))
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y[:split], y[split:]
model = RandomForestRegressor(n_estimators=300, min_samples_leaf=2, max_features=0.9, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
prediction = np.maximum(0, model.predict(X_test))
mae = mean_absolute_error(y_test, prediction)
rmse = float(np.sqrt(mean_squared_error(y_test, prediction)))
r2 = r2_score(y_test, prediction) if len(y_test) > 1 else float("nan")
metrics = {"MAE": mae, "RMSE": rmse, "R2": r2, "train_days": len(y_train), "test_days": len(y_test), "test_start": str(dates[split].date())}
pd.DataFrame([metrics]).to_csv(OUTPUT / "model_metrics.csv", index=False)
print("TIME-ORDERED HOLDOUT EVALUATION")
for key, value in metrics.items():
    print(f"{key}: {value:.3f}" if isinstance(value, (int, float)) else f"{key}: {value}")
# Refit on every available day after recording honest holdout metrics.
model.fit(X, y)
joblib.dump({"model": model, "features": FEATURES, "metrics": metrics}, MODELS / "sales_model.joblib")
print("Final model saved:", MODELS / "sales_model.joblib")
