
"""Comfort-range evaluation and general wellness recommendations.

The ranges come from config.py and are project settings, not medical thresholds.
Recommendations are general suggestions and do not diagnose health conditions.
"""

import math

from config import COMFORT_RANGES, FEATURE_LABELS, FEATURE_UNITS


RECOMMENDATION_TEXT = {
    "distance_cm": (
        "Move the display to a comfortable viewing distance. "
        "Avoid leaning close to read small text."
    ),
    "light_lux": (
        "Adjust room lighting and screen brightness to reduce glare "
        "and make text comfortable to read."
    ),
    "temperature_c": (
        "If the workspace feels too warm or cool, adjust ventilation "
        "or room temperature where practical."
    ),
    "humidity_percent": (
        "If practical, improve room comfort and ventilation when humidity "
        "is outside the configured range."
    ),
    "co2_ppm": (
        "Consider improving ventilation and check that the CO2 sensor "
        "is calibrated and reporting valid readings."
    ),
}


def evaluate_reading(feature: str, value: float) -> dict:
    """Check whether one numeric reading falls within its configured range."""

    if feature not in COMFORT_RANGES:
        raise ValueError(f"Unknown feature: {feature}")

    try:
        numeric_value = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            f"Reading for {feature!r} must be numeric."
        ) from exc

    if not math.isfinite(numeric_value):
        raise ValueError(
            f"Reading for {feature!r} must be a finite number."
        )

    limits = COMFORT_RANGES[feature]
    low = float(limits["min"])
    high = float(limits["max"])

    if numeric_value < low:
        status = "Below range"
        level = "watch"
    elif numeric_value > high:
        status = "Above range"
        level = "watch"
    else:
        status = "Within range"
        level = "ok"

    return {
        "feature": feature,
        "label": FEATURE_LABELS[feature],
        "value": numeric_value,
        "unit": FEATURE_UNITS[feature],
        "min": low,
        "max": high,
        "status": status,
        "level": level,
    }


def get_recommendations(
    readings: dict[str, float] | None,
) -> list[dict[str, str]]:
    """Generate general suggestions for readings outside configured ranges.

    Missing, non-numeric, and non-finite readings are skipped.
    If readings is None, return an empty list so the dashboard can display
    its own empty state when no sensor data is available.
    """

    if readings is None:
        return []

    results = []

    for feature, raw_value in readings.items():
        if feature not in RECOMMENDATION_TEXT:
            continue

        try:
            value = float(raw_value)
        except (TypeError, ValueError):
            continue

        if not math.isfinite(value):
            continue

        evaluation = evaluate_reading(feature, value)

        if evaluation["level"] != "ok":
            results.append(
                {
                    "feature": feature,
                    "title": (
                        f"{evaluation['label']}: "
                        f"{evaluation['status'].lower()}"
                    ),
                    "message": RECOMMENDATION_TEXT[feature],
                    "status": evaluation["status"],
                }
            )

    if not results:
        results.append(
            {
                "feature": "general",
                "title": "No comfort-range flags",
                "message": (
                    "Available readings are within the currently configured "
                    "ranges. Continue to take regular breaks from close-up "
                    "work and use comfortable lighting."
                ),
                "status": "Within range",
            }
        )

    return results