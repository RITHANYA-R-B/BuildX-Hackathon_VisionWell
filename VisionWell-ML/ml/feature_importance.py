from pathlib import Path

import joblib
import pandas as pd
import matplotlib.pyplot as plt


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_ROOT / "models" / "visionwell_decision_tree.joblib"
DATA_PATH = PROJECT_ROOT / "data" / "simulated_sensor_data.csv"
PLOT_DIR = PROJECT_ROOT / "data" / "eda_plots"

PLOT_DIR.mkdir(parents=True, exist_ok=True)


# Load trained model and dataset
model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATA_PATH)


# Features used during training
feature_columns = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm"
]


# Extract feature importance values
importance_values = model.feature_importances_


# Create a table
importance_df = pd.DataFrame({
    "Feature": feature_columns,
    "Importance": importance_values
})


# Sort from highest to lowest
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)


print("Feature Importance:")
print(importance_df.to_string(index=False))


# Create visualization
plt.figure(figsize=(9, 5))

plt.barh(
    importance_df["Feature"],
    importance_df["Importance"]
)

plt.xlabel("Importance Score")
plt.ylabel("Input Feature")
plt.title("VisionWell Decision Tree Feature Importance")

# Display the most important feature at the top
plt.gca().invert_yaxis()

plt.tight_layout()

plot_path = PLOT_DIR / "feature_importance.png"
plt.savefig(plot_path, dpi=300)

plt.show()

print(f"\nFeature-importance plot saved to: {plot_path}")