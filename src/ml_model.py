
import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor, IsolationForest
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "data" / "cleaned_energy_data.csv"
MODELS_PATH = ROOT / "models"
REPORTS_PATH = ROOT / "reports"

MODELS_PATH.mkdir(exist_ok=True)
REPORTS_PATH.mkdir(exist_ok=True)

print("Loading cleaned electricity data...")

df = pd.read_csv(DATA_PATH, parse_dates=["DateTime"])

# Create hourly energy data
hourly = (
    df.set_index("DateTime")["Energy_kWh"]
    .resample("h")
    .sum()
    .to_frame()
)

hourly = hourly.dropna()

hourly.to_csv(DATA_PATH.parent / "hourly_energy_data.csv")

print("Hourly data shape:", hourly.shape)

# Create forecasting features
hourly["Hour"] = hourly.index.hour
hourly["DayOfWeek"] = hourly.index.dayofweek

hourly["Lag_1"] = hourly["Energy_kWh"].shift(1)
hourly["Lag_24"] = hourly["Energy_kWh"].shift(24)

hourly["Rolling_24"] = (
    hourly["Energy_kWh"]
    .shift(1)
    .rolling(24)
    .mean()
)

hourly = hourly.dropna()

features = [
    "Hour",
    "DayOfWeek",
    "Lag_1",
    "Lag_24",
    "Rolling_24"
]

X = hourly[features]
y = hourly["Energy_kWh"]

# Chronological train-test split
split = int(len(hourly) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

print("Training forecasting model...")

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("\nForecast Model Results")
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))

# Save forecasting model
joblib.dump(model, MODELS_PATH / "forecast_model.pkl")

# Save actual vs predicted results
results = pd.DataFrame({
    "DateTime": X_test.index,
    "Actual_Energy_kWh": y_test.values,
    "Predicted_Energy_kWh": predictions
})

results.to_csv(
    REPORTS_PATH / "forecast_results.csv",
    index=False
)

# Anomaly detection
print("\nTraining anomaly detection model...")

anomaly_model = IsolationForest(
    contamination=0.02,
    random_state=42
)

anomaly_model.fit(hourly[["Energy_kWh"]])

hourly["Anomaly"] = anomaly_model.predict(
    hourly[["Energy_kWh"]]
)

# -1 means anomaly, 1 means normal
hourly["Anomaly"] = hourly["Anomaly"].map({
    -1: "Anomaly",
    1: "Normal"
})

joblib.dump(
    anomaly_model,
    MODELS_PATH / "anomaly_model.pkl"
)

hourly.to_csv(
    REPORTS_PATH / "anomaly_results.csv"
)

print("\nAnomaly count:")
print((hourly["Anomaly"] == "Anomaly").sum())

print("\nMachine Learning completed successfully!")
print("Models saved in models folder.")
print("Results saved in reports folder.")
