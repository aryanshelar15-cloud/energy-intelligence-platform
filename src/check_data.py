
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data") / "household_power_consumption.txt"

print("Checking dataset...")

df = pd.read_csv(
    DATA_PATH,
    sep=";",
    na_values="?",
    nrows=1000
)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDataset loaded successfully!")
