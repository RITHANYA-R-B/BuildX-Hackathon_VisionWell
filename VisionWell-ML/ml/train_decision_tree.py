import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report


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
# 5. Create the Decision Tree model
# --------------------------------

model = DecisionTreeClassifier(
    max_depth=5,
    random_state=42
)


# --------------------------------
# 6. Train the model
# --------------------------------

model.fit(X_train, y_train)

print("Decision Tree model trained successfully.")


# --------------------------------
# 7. Make predictions
# --------------------------------

y_pred = model.predict(X_test)


# --------------------------------
# 8. Evaluate accuracy
# --------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")


# --------------------------------
# 9. Display classification report
# --------------------------------

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


print("Training and evaluation completed successfully.")