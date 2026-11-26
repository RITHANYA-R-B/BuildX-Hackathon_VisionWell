import pandas as pd
from pathlib import Path


# --------------------------------
# 1. Locate the dataset
# --------------------------------

dataset_path = (
    Path(__file__).parent.parent
    / "data"
    / "simulated_sensor_data.csv"
)


# --------------------------------
# 2. Load the dataset
# --------------------------------

df = pd.read_csv(dataset_path)


# --------------------------------
# 3. Select input features
# --------------------------------

feature_columns = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm"
]


X = df[feature_columns]


# --------------------------------
# 4. Select target variable
# --------------------------------

y = df["risk_level"]


# --------------------------------
# 5. Display information
# --------------------------------

print("========== DATA PREPARATION ==========\n")

print("Feature columns:")
print(feature_columns)

print("\nFeature data shape:")
print(X.shape)

print("\nTarget data shape:")
print(y.shape)

print("\nFirst five feature rows:")
print(X.head())

print("\nFirst five target values:")
print(y.head())

print("\nTarget distribution:")
print(y.value_counts())

print("\nMissing values in features:")
print(X.isnull().sum())

print("\nMissing values in target:")
print(y.isnull().sum())

print("\nData preparation completed successfully.")