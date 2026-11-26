
from datetime import datetime, timezone

import requests
import math

SENSOR_URL = "http://127.0.0.1:5001/latest"

# Consider a reading stale after 60 seconds without a new update.
MAX_READING_AGE_SECONDS = 60



def get_latest_sensor_readings():
    """Build the model inputs from the latest ESP32 reading.

    CO2 remains synthetic until a suitable CO2 sensor is available.
    """
    import random

    try:
        response = requests.get(
            "http://127.0.0.1:5001/latest-esp32",
            timeout=3,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return None

    if data.get("status") == "waiting":
        return None

    timestamp = data.get("received_at")
    if not timestamp:
        return None

    try:
        received_at = datetime.fromisoformat(
            timestamp.replace("Z", "+00:00")
        )
        age = (
            datetime.now(timezone.utc)
            - received_at.astimezone(timezone.utc)
        ).total_seconds()
    except (ValueError, TypeError):
        return None

    if age < 0 or age > MAX_READING_AGE_SECONDS:
        return None

    # Required physical sensor readings
    required = (
        "distance_cm",
        "light_lux",
        "temperature_c",
        "humidity_percent",
    )

    try:
        values = {key: float(data[key]) for key in required}
    except (KeyError, TypeError, ValueError):
        return None

    # Do not send missing or invalid physical readings to the model.
    if not all(math.isfinite(v) for v in values.values()):
        return None

    # Temporary demonstration value, NOT a real CO2 measurement.
    # Replace this with a fixed documented simulation or configured
    # simulation source so that the input is reproducible.
    co2_ppm = 700.0

    return {
        **values,
        "co2_ppm": co2_ppm,
        "co2_is_synthetic": True,
        "mq135_raw": data.get("mq135_raw"),
        "received_at": timestamp,
    }


def get_latest_esp32_readings():
    """Return recent raw ESP32 readings, or None if unavailable/stale."""
    try:
        response = requests.get(
            "http://127.0.0.1:5001/latest-esp32",
            timeout=3,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        return None

    if data.get("status") == "waiting":
        return None

    timestamp = data.get("received_at")
    if not timestamp:
        return None

    try:
        received_at = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        age = (
            datetime.now(timezone.utc)
            - received_at.astimezone(timezone.utc)
        ).total_seconds()
    except (ValueError, TypeError):
        return None

    if age < 0 or age > MAX_READING_AGE_SECONDS:
        return None

    return {
        field: data.get(field)
        for field in (
            "distance_cm",
            "ldr_raw",
            "light_condition",
            "temperature_c",
            "humidity_percent",
            "mq2_raw",
            "wellness_score",
            "risk_status",
        )
    } | {"received_at": timestamp}
