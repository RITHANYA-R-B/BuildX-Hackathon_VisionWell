import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


# Locate the dataset
dataset_path = (
    Path(__file__).parent.parent
    / "data"
    / "simulated_sensor_data.csv"
)


# Load the dataset
df = pd.read_csv(dataset_path)


print("========== EXPLORATORY DATA ANALYSIS ==========\n")


# --------------------------------
# 1. Basic dataset information
# --------------------------------

print("1. Dataset Information:")
print(df.info())


# --------------------------------
# 2. Statistical summary
# --------------------------------

print("\n2. Statistical Summary:")
print(df.describe())


# --------------------------------
# 3. Risk-level distribution
# --------------------------------

print("\n3. Risk-Level Distribution:")
print(df["risk_level"].value_counts())


# --------------------------------
# 4. Create output folder
# --------------------------------

output_folder = (
    Path(__file__).parent.parent
    / "data"
    / "eda_plots"
)

output_folder.mkdir(parents=True, exist_ok=True)


# --------------------------------
# 5. Risk-level count plot
# --------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="risk_level",
    order=["Low Risk", "Moderate Risk", "High Risk"]
)

plt.title("Risk-Level Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Number of Samples")
plt.tight_layout()

plt.savefig(output_folder / "risk_distribution.png")
plt.show()


# --------------------------------
# 6. Feature distributions
# --------------------------------

numeric_features = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm"
]

for feature in numeric_features:

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x=feature,
        kde=True
    )

    plt.title(f"Distribution of {feature}")
    plt.xlabel(feature)
    plt.ylabel("Frequency")
    plt.tight_layout()

    safe_filename = feature + "_distribution.png"
    plt.savefig(output_folder / safe_filename)
    plt.show()


# --------------------------------
# 7. Feature comparison by risk
# --------------------------------

for feature in numeric_features:

    plt.figure(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="risk_level",
        y=feature,
        order=["Low Risk", "Moderate Risk", "High Risk"]
    )

    plt.title(f"{feature} Across Risk Levels")
    plt.xlabel("Risk Level")
    plt.ylabel(feature)
    plt.tight_layout()

    safe_filename = feature + "_by_risk.png"
    plt.savefig(output_folder / safe_filename)
    plt.show()


# --------------------------------
# 8. Correlation heatmap
# --------------------------------

plt.figure(figsize=(9, 6))

correlation_matrix = df[numeric_features].corr()

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")
plt.tight_layout()

plt.savefig(output_folder / "correlation_heatmap.png")
plt.show()


print("\nEDA completed successfully.")
print(f"Plots saved in: {output_folder}")