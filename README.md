# Energy Intelligence Platform

An end-to-end Data Analytics and Machine Learning project that analyzes household electricity consumption, forecasts energy usage, and detects unusual consumption patterns through an interactive dashboard.

## Project Features

- Electricity consumption analysis
- Interactive Streamlit dashboard
- Daily and hourly energy consumption charts
- Electricity bill estimation
- Energy forecasting using Random Forest
- Anomaly detection using Isolation Forest
- SQLite database integration
- Date-based filtering
- Downloadable filtered energy data

## Dashboard

The dashboard provides an overview of electricity consumption, energy forecasting, and anomaly detection.

## Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Scikit-learn
- Streamlit
- SQLite
- Joblib

## Dataset

Individual Household Electric Power Consumption dataset from the UCI Machine Learning Repository.

Dataset: https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption

## Project Structure

```text
energy-intelligence/
├── dashboard/
│   └── app.py
├── src/
│   ├── check_data.py
│   ├── clean_data.py
│   ├── eda.py
│   └── ml_model.py
├── data/        # Dataset and processed data (not uploaded)
├── models/      # Trained models (not uploaded)
├── reports/     # Generated reports (not uploaded)
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run data cleaning:

```bash
python src/clean_data.py
```

Run exploratory data analysis:

```bash
python src/eda.py
```

Train the machine learning models:

```bash
python src/ml_model.py
```

Launch the dashboard:

```bash
python -m streamlit run dashboard/app.py
```

## Machine Learning

### Energy Forecasting

A Random Forest Regressor is used to predict hourly energy consumption.

### Anomaly Detection

Isolation Forest is used to identify unusual hourly electricity consumption patterns.

## Author

Aryan Shelar  
Electronics and Telecommunication Engineering (EXTC)
