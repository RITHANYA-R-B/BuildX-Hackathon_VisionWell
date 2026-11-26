import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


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
# 4. Split the dataset
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# --------------------------------
# 5. Test different tree depths
# --------------------------------

tree_depths = [3, 5, 8, 10, None]

results = []


for depth in tree_depths:

    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    results.append({
        "max_depth": depth,
        "accuracy": accuracy
    })


# --------------------------------
# 6. Display comparison
# --------------------------------

results_df = pd.DataFrame(results)

results_df["accuracy_percentage"] = (
    results_df["accuracy"] * 100
)

print("========== DECISION TREE COMPARISON ==========\n")

print(results_df.to_string(index=False))

print("\nComparison completed successfully.")