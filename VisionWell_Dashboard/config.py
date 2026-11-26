
"""
VisionWell configuration.
Comfort ranges are initial project settings, not medical thresholds.
Adjust them after reviewing reliable guidance and testing your sensor setup.
"""

FEATURE_ORDER = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm",
]

FEATURE_LABELS = {
    "distance_cm": "Viewing distance",
    "light_lux": "Ambient light",
    "temperature_c": "Temperature",
    "humidity_percent": "Humidity",
    "co2_ppm": "CO₂ level",
}

FEATURE_UNITS = {
    "distance_cm": "cm",
    "light_lux": "lux",
    "temperature_c": "°C",
    "humidity_percent": "%",
    "co2_ppm": "ppm",
}

# Initial illustrative ranges for dashboard feedback only.
# These are not validated medical or diagnostic thresholds.
COMFORT_RANGES = {
    "distance_cm": {"min": 50.0, "max": 75.0},
    "light_lux": {"min": 300.0, "max": 750.0},
    "temperature_c": {"min": 20.0, "max": 26.0},
    "humidity_percent": {"min": 30.0, "max": 60.0},
    "co2_ppm": {"min": 0.0, "max": 1000.0},
}

RISK_LABELS = ["Low", "Moderate", "High"]