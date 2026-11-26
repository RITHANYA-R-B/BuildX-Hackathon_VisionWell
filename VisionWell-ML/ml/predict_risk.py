import pandas as pd
import joblib

from pathlib import Path


# --------------------------------
# 1. Locate the project files
# --------------------------------

project_root = Path(__file__).parent.parent

model_path = (
    project_root
    / "models"
    / "visionwell_decision_tree.joblib"
)


# --------------------------------
# 2. Load the trained model
# --------------------------------

model = joblib.load(model_path)


# --------------------------------
# 3. Get sensor values from user
# --------------------------------

print("========== VISIONWELL RISK PREDICTION ==========\n")

distance_cm = float(
    input("Enter viewing distance in cm: ")
)

light_lux = float(
    input("Enter ambient light in lux: ")
)

temperature_c = float(
    input("Enter temperature in °C: ")
)

humidity_percent = float(
    input("Enter humidity percentage: ")
)

co2_ppm = float(
    input("Enter CO2 level in ppm: ")
)


# --------------------------------
# 4. Create input DataFrame
# --------------------------------

input_data = pd.DataFrame([{
    "distance_cm": distance_cm,
    "light_lux": light_lux,
    "temperature_c": temperature_c,
    "humidity_percent": humidity_percent,
    "co2_ppm": co2_ppm
}])


# --------------------------------
# 5. Predict risk level
# --------------------------------

prediction = model.predict(input_data)


# --------------------------------
# 6. Display prediction
# --------------------------------

predicted_risk = prediction[0]

print("\n========== PREDICTION RESULT ==========")
print(f"Predicted Risk Level: {predicted_risk}")


# --------------------------------
# 7. Display prediction probabilities
# --------------------------------

probabilities = model.predict_proba(input_data)[0]
class_names = model.classes_

print("\nPrediction Probabilities:")

for class_name, probability in zip(
    class_names,
    probabilities
):
    print(
        f"{class_name}: {probability * 100:.2f}%"
    )


print("\nPrediction completed successfully.")