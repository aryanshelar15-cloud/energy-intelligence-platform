<<<<<<< HEAD


\# Energy Intelligence Platform



An end-to-end Data Analytics and Machine Learning project that analyzes household electricity consumption, forecasts energy usage, and detects unusual consumption patterns.



\## Project Features



\- Electricity consumption analysis

\- Interactive Streamlit dashboard

\- Daily and hourly energy charts

\- Electricity bill estimation

\- Energy forecasting using Random Forest

\- Anomaly detection using Isolation Forest

\- SQLite database integration

\- Downloadable filtered data



\## Technologies Used



\- Python

\- Pandas

\- NumPy

\- Plotly

\- Scikit-learn

\- Streamlit

\- SQLite

\- Joblib



\## Dataset



Individual Household Electric Power Consumption dataset from the UCI Machine Learning Repository.



Dataset link:

https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption



\## Project Structure



energy-intelligence/

\- data/

\- src/

\- models/

\- dashboard/

\- reports/

\- README.md

\- requirements.txt



\## How to Run



Install the required libraries:



```bash

python -m pip install -r requirements.txt

```



Run data cleaning:



```bash

python src/clean\_data.py

```



Run exploratory data analysis:



```bash

python src/eda.py

```



Train the machine learning models:



```bash

python src/ml\_model.py

```



Launch the dashboard:



```bash

python -m streamlit run dashboard/app.py

```



\## Machine Learning



\### Energy Forecasting

Random Forest Regressor is used to predict hourly energy consumption.



\### Anomaly Detection

Isolation Forest is used to identify unusual hourly energy consumption.



\## Author



EXTC Engineering Student



=======
# energy-intelligence-platform
End-to-end energy analytics platform with electricity forecasting and anomaly detection using Python and Machine Learning.
>>>>>>> 7e727040fe11fe601514c2bd05e87e3ad370978d
