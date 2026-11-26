import pandas as pd

from pathlib import Path
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.tree import DecisionTreeClassifier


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
# 4. Define cross-validation method
# --------------------------------

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


# --------------------------------
# 5. Define models to compare
# --------------------------------

models = {
    "Depth 10, Leaf 1, Gini": DecisionTreeClassifier(
        max_depth=10,
        min_samples_leaf=1,
        criterion="gini",
        random_state=42
    ),

    "Depth 8, Leaf 1, Gini": DecisionTreeClassifier(
        max_depth=8,
        min_samples_leaf=1,
        criterion="gini",
        random_state=42
    ),

    "Depth 10, Leaf 5, Entropy": DecisionTreeClassifier(
        max_depth=10,
        min_samples_leaf=5,
        criterion="entropy",
        random_state=42
    ),

    "Depth 10, Leaf 5, Gini": DecisionTreeClassifier(
        max_depth=10,
        min_samples_leaf=5,
        criterion="gini",
        random_state=42
    ),

    "Depth 10, Leaf 10, Gini": DecisionTreeClassifier(
        max_depth=10,
        min_samples_leaf=10,
        criterion="gini",
        random_state=42
    )
}


# --------------------------------
# 6. Perform cross-validation
# --------------------------------

results = []

for model_name, model in models.items():

    scores = cross_val_score(
        model,
        X,
        y,
        cv=cv,
        scoring="accuracy"
    )

    results.append({
        "model": model_name,
        "fold_1": round(scores[0] * 100, 2),
        "fold_2": round(scores[1] * 100, 2),
        "fold_3": round(scores[2] * 100, 2),
        "fold_4": round(scores[3] * 100, 2),
        "fold_5": round(scores[4] * 100, 2),
        "mean_accuracy": round(scores.mean() * 100, 2),
        "std_deviation": round(scores.std() * 100, 2)
    })


# --------------------------------
# 7. Display results
# --------------------------------

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="mean_accuracy",
    ascending=False
)

print("========== 5-FOLD CROSS-VALIDATION ==========\n")

print(results_df.to_string(index=False))

print("\nCross-validation completed successfully.")