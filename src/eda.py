
import pandas as pd
import plotly.express as px
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "cleaned_energy_data.csv"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

print("Loading cleaned data...")

df = pd.read_csv(DATA_PATH, parse_dates=["DateTime"])

# Daily energy consumption
daily = (
    df.groupby(df["DateTime"].dt.date)["Energy_kWh"]
    .sum()
    .reset_index()
)

daily.columns = ["Date", "Energy_kWh"]

fig1 = px.line(
    daily,
    x="Date",
    y="Energy_kWh",
    title="Daily Electricity Consumption",
    labels={
        "Date": "Date",
        "Energy_kWh": "Energy (kWh)"
    }
)

fig1.write_html(REPORTS / "daily_consumption.html")

# Hourly average power consumption
hourly = (
    df.groupby("Hour")["Global_active_power"]
    .mean()
    .reset_index()
)

fig2 = px.bar(
    hourly,
    x="Hour",
    y="Global_active_power",
    title="Average Power Consumption by Hour",
    labels={
        "Hour": "Hour of Day",
        "Global_active_power": "Average Power (kW)"
    }
)

fig2.write_html(REPORTS / "hourly_consumption.html")

# Energy consumption by day of week
weekday = (
    df.groupby("DayOfWeek")["Energy_kWh"]
    .mean()
    .reset_index()
)

fig3 = px.bar(
    weekday,
    x="DayOfWeek",
    y="Energy_kWh",
    title="Average Energy Consumption by Day of Week"
)

fig3.write_html(REPORTS / "weekday_consumption.html")

print("\nEDA completed successfully!")
print("Charts saved inside the reports folder.")
