
from pathlib import Path

import joblib
import pandas as pd

from config import FEATURE_ORDER

# Root folder of VisionWell_Dashboard
PROJECT_ROOT = Path(__file__).resolve().parent

# Model file inside the models folder
MODEL_PATH = PROJECT_ROOT / "models" / "visionwell_decision_tree.joblib"


def load_model():
    """Load the VisionWell model."""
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
    co2_ppm,
):
    """Predict the risk category from five sensor readings."""

    model = load_model()

    input_data = pd.DataFrame(
        [[
            distance_cm,
            light_lux,
            temperature_c,
            humidity_percent,
            co2_ppm,
        ]],
        columns=FEATURE_ORDER,
    )

    prediction = model.predict(input_data)[0]

    probabilities = {}

    if hasattr(model, "predict_proba"):
        probability_values = model.predict_proba(input_data)[0]

        probabilities = {
            str(class_name): round(float(probability) * 100, 2)
            for class_name, probability in zip(
                model.classes_, probability_values
            )
        }

    return {
        "risk_level": str(prediction),
        "probabilities": probabilities,
        "input_data": input_data.to_dict(orient="records")[0],
    }