import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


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
# 5. Create improved model
# --------------------------------

model = DecisionTreeClassifier(
    max_depth=10,
    random_state=42
)


# --------------------------------
# 6. Train the model
# --------------------------------

model.fit(X_train, y_train)


# --------------------------------
# 7. Generate predictions
# --------------------------------

train_predictions = model.predict(X_train)
test_predictions = model.predict(X_test)


# --------------------------------
# 8. Calculate accuracy
# --------------------------------

train_accuracy = accuracy_score(
    y_train,
    train_predictions
)

test_accuracy = accuracy_score(
    y_test,
    test_predictions
)


print("========== IMPROVED MODEL EVALUATION ==========\n")

print(f"Training Accuracy: {train_accuracy * 100:.2f}%")
print(f"Testing Accuracy:  {test_accuracy * 100:.2f}%")


# --------------------------------
# 9. Classification report
# --------------------------------

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        test_predictions
    )
)


# --------------------------------
# 10. Confusion matrix
# --------------------------------

labels = [
    "Low Risk",
    "Moderate Risk",
    "High Risk"
]

cm = confusion_matrix(
    y_test,
    test_predictions,
    labels=labels
)

print("\nConfusion Matrix:")
print(cm)


# --------------------------------
# 11. Plot confusion matrix
# --------------------------------

plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    xticklabels=labels,
    yticklabels=labels
)

plt.title("Decision Tree Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.tight_layout()

output_folder = (
    Path(__file__).parent.parent
    / "data"
    / "eda_plots"
)

output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(
    output_folder / "decision_tree_confusion_matrix.png"
)

plt.show()


print("\nEvaluation completed successfully.")