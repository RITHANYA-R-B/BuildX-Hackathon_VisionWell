import pandas as pd
import joblib

from pathlib import Path
from sklearn.tree import DecisionTreeClassifier


# --------------------------------
# 1. Locate the dataset
# --------------------------------

project_root = Path(__file__).parent.parent

dataset_path = (
    project_root
    / "data"
    / "simulated_sensor_data.csv"
)


# --------------------------------
# 2. Define model output path
# --------------------------------

model_folder = project_root / "models"
model_folder.mkdir(parents=True, exist_ok=True)

model_path = model_folder / "visionwell_decision_tree.joblib"


# --------------------------------
# 3. Load the dataset
# --------------------------------

df = pd.read_csv(dataset_path)


# --------------------------------
# 4. Select features and target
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
# 5. Create selected model
# --------------------------------

model = DecisionTreeClassifier(
    max_depth=10,
    min_samples_leaf=5,
    criterion="entropy",
    random_state=42
)


# --------------------------------
# 6. Train using complete dataset
# --------------------------------

model.fit(X, y)


# --------------------------------
# 7. Save the trained model
# --------------------------------

joblib.dump(model, model_path)


print("========== FINAL MODEL SAVING ==========\n")

print("Final model trained successfully.")
print(f"Model saved at: {model_path}")

print("\nModel configuration:")
print("Algorithm: Decision Tree Classifier")
print("Maximum depth: 10")
print("Minimum samples per leaf: 5")
print("Criterion: entropy")

print("\nFeatures used:")
for feature in feature_columns:
    print(f"- {feature}")

print("\nModel saving completed successfully.")