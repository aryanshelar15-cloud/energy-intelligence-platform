
import pandas as pd
import sqlite3
from pathlib import Path

# Project folders
ROOT = Path(__file__).resolve().parents[1]
DATA_FOLDER = ROOT / "data"
REPORT_FOLDER = ROOT / "reports"

REPORT_FOLDER.mkdir(exist_ok=True)

# Read original dataset
print("Loading electricity dataset...")

df = pd.read_csv(
    DATA_FOLDER / "household_power_consumption.txt",
    sep=";",
    na_values="?"
)

print("Original dataset shape:", df.shape)

# Combine Date and Time
print("Converting date and time...")

df["DateTime"] = pd.to_datetime(
    df["Date"] + " " + df["Time"],
    format="%d/%m/%Y %H:%M:%S",
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["DateTime"])

# Remove duplicate records
df = df.drop_duplicates()

# Sort by date and time
df = df.sort_values("DateTime")

# Convert measurement columns to numeric
numeric_columns = [
    "Global_active_power",
    "Global_reactive_power",
    "Voltage",
    "Global_intensity",
    "Sub_metering_1",
    "Sub_metering_2",
    "Sub_metering_3"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Fill small gaps in active power
print("Handling missing values...")

df["Global_active_power"] = (
    df["Global_active_power"]
    .interpolate(limit=6)
)

# Remove remaining missing active power values
df = df.dropna(subset=["Global_active_power"])

# Create useful time-based features
df["Hour"] = df["DateTime"].dt.hour
df["Day"] = df["DateTime"].dt.day
df["Month"] = df["DateTime"].dt.month
df["DayOfWeek"] = df["DateTime"].dt.dayofweek

# Calculate energy consumption
# Dataset contains readings every minute
df["Energy_kWh"] = df["Global_active_power"] / 60

# Save cleaned CSV
csv_path = DATA_FOLDER / "cleaned_energy_data.csv"

df.to_csv(csv_path, index=False)

print("Cleaned CSV saved:", csv_path)

# Save data to SQLite database
db_path = DATA_FOLDER / "energy.db"

print("Creating SQLite database...")

with sqlite3.connect(db_path) as connection:
    df.to_sql(
        "energy_data",
        connection,
        if_exists="replace",
        index=False
    )

print("SQLite database saved:", db_path)

print("\nFinal dataset shape:", df.shape)
print("\nMissing values in active power:")
print(df["Global_active_power"].isnull().sum())

print("\nData cleaning completed successfully!")
