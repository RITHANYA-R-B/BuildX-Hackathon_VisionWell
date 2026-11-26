import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split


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
# 3. Select features and target
# --------------------------------

feature_columns = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm"
]

X = df[feature_columns]
y = df["risk_level"]


# --------------------------------
# 4. Split into training and testing
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# --------------------------------
# 5. Display split information
# --------------------------------

print("========== TRAIN-TEST SPLIT ==========\n")

print("Original dataset:")
print(f"X shape: {X.shape}")
print(f"y shape: {y.shape}")

print("\nTraining data:")
print(f"X_train shape: {X_train.shape}")
print(f"y_train shape: {y_train.shape}")

print("\nTesting data:")
print(f"X_test shape: {X_test.shape}")
print(f"y_test shape: {y_test.shape}")


# --------------------------------
# 6. Display class distribution
# --------------------------------

print("\nTraining target distribution:")
print(y_train.value_counts())

print("\nTesting target distribution:")
print(y_test.value_counts())


print("\nTrain-test split completed successfully.")