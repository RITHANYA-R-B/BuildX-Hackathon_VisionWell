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
# 5. Define model configurations
# --------------------------------

configurations = [
    {
        "max_depth": 5,
        "min_samples_leaf": 1,
        "criterion": "gini"
    },
    {
        "max_depth": 8,
        "min_samples_leaf": 1,
        "criterion": "gini"
    },
    {
        "max_depth": 10,
        "min_samples_leaf": 1,
        "criterion": "gini"
    },
    {
        "max_depth": 8,
        "min_samples_leaf": 3,
        "criterion": "gini"
    },
    {
        "max_depth": 8,
        "min_samples_leaf": 5,
        "criterion": "gini"
    },
    {
        "max_depth": 10,
        "min_samples_leaf": 5,
        "criterion": "gini"
    },
    {
        "max_depth": 10,
        "min_samples_leaf": 10,
        "criterion": "gini"
    },
    {
        "max_depth": 10,
        "min_samples_leaf": 5,
        "criterion": "entropy"
    },
    {
        "max_depth": None,
        "min_samples_leaf": 5,
        "criterion": "gini"
    }
]


# --------------------------------
# 6. Train and compare models
# --------------------------------

results = []

for config in configurations:

    model = DecisionTreeClassifier(
        max_depth=config["max_depth"],
        min_samples_leaf=config["min_samples_leaf"],
        criterion=config["criterion"],
        random_state=42
    )

    model.fit(X_train, y_train)

    train_predictions = model.predict(X_train)
    test_predictions = model.predict(X_test)

    train_accuracy = accuracy_score(
        y_train,
        train_predictions
    )

    test_accuracy = accuracy_score(
        y_test,
        test_predictions
    )

    results.append({
        "max_depth": config["max_depth"],
        "min_samples_leaf": config["min_samples_leaf"],
        "criterion": config["criterion"],
        "training_accuracy": round(train_accuracy * 100, 2),
        "testing_accuracy": round(test_accuracy * 100, 2),
        "accuracy_gap": round(
            (train_accuracy - test_accuracy) * 100,
            2
        )
    })


# --------------------------------
# 7. Display results
# --------------------------------

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="testing_accuracy",
    ascending=False
)

print("========== DECISION TREE HYPERPARAMETER TUNING ==========\n")

print(results_df.to_string(index=False))

print("\nTuning completed successfully.")