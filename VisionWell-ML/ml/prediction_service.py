from pathlib import Path

import joblib
import pandas as pd


# Get the VisionWell project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Model file location
MODEL_PATH = PROJECT_ROOT / "models" / "visionwell_decision_tree.joblib"


# Feature order must remain exactly the same as during training
FEATURE_COLUMNS = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm"
]


def load_model():
    """
    Load the trained VisionWell Decision Tree model.
    """
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found at: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


def predict_risk(
    distance_cm,
    light_lux,
    temperature_c,
    humidity_percent,
    co2_ppm
):
    """
    Predict the wellness risk level using five input parameters.
    """

    # Load the trained model
    model = load_model()

    # Prepare input data in the same format used during training
    input_data = pd.DataFrame(
        [[
            distance_cm,
            light_lux,
            temperature_c,
            humidity_percent,
            co2_ppm
        ]],
        columns=FEATURE_COLUMNS
    )

    # Predict risk category
    prediction = model.predict(input_data)[0]

    # Get probability values
    probability_values = model.predict_proba(input_data)[0]

    probabilities = {
        class_name: round(float(probability) * 100, 2)
        for class_name, probability
        in zip(model.classes_, probability_values)
    }

    return {
        "risk_level": prediction,
        "probabilities": probabilities,
        "input_data": input_data.to_dict(orient="records")[0]
    }