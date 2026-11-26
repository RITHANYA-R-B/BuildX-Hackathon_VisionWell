import pandas as pd
from pathlib import Path


# Locate the dataset file
dataset_path = (
    Path(__file__).parent.parent
    / "data"
    / "simulated_sensor_data.csv"
)


# Load the dataset
df = pd.read_csv(dataset_path)


print("========== DATASET QUALITY REPORT ==========\n")


# 1. Display dataset shape
print("1. Dataset Shape:")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")


# 2. Display column names
print("\n2. Column Names:")
print(list(df.columns))


# 3. Check missing values
print("\n3. Missing Values:")
print(df.isnull().sum())


# 4. Check duplicate rows
print("\n4. Duplicate Rows:")
print(df.duplicated().sum())


# 5. Check risk-level distribution
print("\n5. Risk-Level Distribution:")
print(df["risk_level"].value_counts())


# 6. Display statistical summary
print("\n6. Statistical Summary:")
print(df.describe())


# 7. Display first five rows
print("\n7. First Five Rows:")
print(df.head())


print("\n========== QUALITY CHECK COMPLETED ==========")