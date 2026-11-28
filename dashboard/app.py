
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "data" / "cleaned_energy_data.csv"
ANOMALY_PATH = ROOT / "reports" / "anomaly_results.csv"
FORECAST_PATH = ROOT / "reports" / "forecast_results.csv"

st.set_page_config(
    page_title="Energy Intelligence",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Energy Intelligence Dashboard")
st.caption("Electricity Consumption | Forecasting | Anomaly Detection")

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["DateTime"])
    return df

df = load_data()

# Sidebar date filter
st.sidebar.header("Dashboard Filters")

min_date = df["DateTime"].min().date()
max_date = df["DateTime"].max().date()

start_date = st.sidebar.date_input(
    "Start date",
    value=min_date,
    min_value=min_date,
    max_value=max_date
)

end_date = st.sidebar.date_input(
    "End date",
    value=max_date,
    min_value=min_date,
    max_value=max_date
)

if start_date > end_date:
    st.error("Start date must be before end date.")
    st.stop()

filtered = df[
    (df["DateTime"].dt.date >= start_date) &
    (df["DateTime"].dt.date <= end_date)
].copy()

if filtered.empty:
    st.warning("No data available for this date range.")
    st.stop()

# KPIs
total_energy = filtered["Energy_kWh"].sum()
avg_power = filtered["Global_active_power"].mean()
peak_power = filtered["Global_active_power"].max()

col1, col2, col3 = st.columns(3)

col1.metric("Total Energy", f"{total_energy:,.2f} kWh")
col2.metric("Average Power", f"{avg_power:.2f} kW")
col3.metric("Peak Power", f"{peak_power:.2f} kW")

st.divider()

# Daily chart
daily = (
    filtered.groupby(filtered["DateTime"].dt.date)["Energy_kWh"]
    .sum()
    .reset_index()
)

daily.columns = ["Date", "Energy_kWh"]

fig_daily = px.line(
    daily,
    x="Date",
    y="Energy_kWh",
    title="Daily Electricity Consumption",
    markers=True
)

st.plotly_chart(fig_daily, use_container_width=True)

# Hourly chart
hourly = (
    filtered.groupby("Hour")["Global_active_power"]
    .mean()
    .reset_index()
)

fig_hourly = px.bar(
    hourly,
    x="Hour",
    y="Global_active_power",
    title="Average Power Consumption by Hour"
)

st.plotly_chart(fig_hourly, use_container_width=True)

# Estimated electricity bill
st.subheader("Estimated Electricity Bill")

tariff = st.number_input(
    "Electricity rate (₹ per kWh)",
    min_value=0.0,
    value=8.0,
    step=0.5
)

estimated_bill = total_energy * tariff

st.metric("Estimated Bill", f"₹ {estimated_bill:,.2f}")

st.caption("Estimate only. Actual bills may include fixed charges, taxes, and slab rates.")

# Anomaly results
st.subheader("Anomaly Detection")

if ANOMALY_PATH.exists():
    anomalies = pd.read_csv(
        ANOMALY_PATH,
        parse_dates=["DateTime"],
        index_col="DateTime"
    )

    anomaly_count = (
        anomalies["Anomaly"] == "Anomaly"
    ).sum()

    st.metric("Detected Unusual Hourly Readings", int(anomaly_count))

    st.dataframe(
        anomalies[anomalies["Anomaly"] == "Anomaly"].head(20),
        use_container_width=True
    )
else:
    st.info("Run the machine learning script to generate anomaly results.")

# Forecast results
st.subheader("Energy Forecast")

if FORECAST_PATH.exists():
    forecast = pd.read_csv(
        FORECAST_PATH,
        parse_dates=["DateTime"]
    )

    fig_forecast = px.line(
        forecast.tail(168),
        x="DateTime",
        y=["Actual_Energy_kWh", "Predicted_Energy_kWh"],
        title="Actual vs Predicted Energy (Recent 168 Hours)"
    )

    st.plotly_chart(fig_forecast, use_container_width=True)
else:
    st.info("Run the machine learning script to generate forecast results.")

# Download filtered data
st.subheader("Download Data")

csv_data = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Electricity Data",
    data=csv_data,
    file_name="filtered_energy_data.csv",
    mime="text/csv"
)

st.success("Energy Intelligence Dashboard loaded successfully!")
