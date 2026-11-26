
from datetime import datetime, timezone
from math import isfinite
import math
from threading import Lock

from flask import Flask, jsonify, request

app = Flask(__name__)

# Store the latest valid reading while the receiver is running.
_latest_readings = None
_readings_lock = Lock()

REQUIRED_FIELDS = [
    "distance_cm",
    "light_lux",
    "temperature_c",
    "humidity_percent",
    "co2_ppm",
]


def validate_readings(payload):
    """Validate and normalize incoming sensor values."""
    if not isinstance(payload, dict):
        raise ValueError("Request body must be a JSON object.")

    readings = {}

    for field in REQUIRED_FIELDS:
        if field not in payload:
            raise ValueError(f"Missing required field: {field}")

        value = payload[field]

        # Reject booleans, strings, nulls and non-finite numbers.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field} must be a number.")

        value = float(value)

        if not isfinite(value):
            raise ValueError(f"{field} must be finite.")

        readings[field] = value

    # Basic physical plausibility checks, not wellness thresholds.
    if readings["distance_cm"] < 0:
        raise ValueError("distance_cm cannot be negative.")
    if readings["light_lux"] < 0:
        raise ValueError("light_lux cannot be negative.")
    if not 0 <= readings["humidity_percent"] <= 100:
        raise ValueError("humidity_percent must be between 0 and 100.")
    if readings["co2_ppm"] < 0:
        raise ValueError("co2_ppm cannot be negative.")

    return readings


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "VisionWell sensor receiver"})


@app.post("/sensor-data")
def receive_sensor_data():
    global _latest_readings

    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify({"error": "Send a valid JSON request body."}), 400

    try:
        readings = validate_readings(payload)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    received_at = datetime.now(timezone.utc).isoformat()

    record = {
        **readings,
        "received_at": received_at,
    }

    with _readings_lock:
        _latest_readings = record

    return jsonify({
        "message": "Sensor readings received successfully.",
        "readings": record,
    }), 201


@app.get("/latest")
def latest_sensor_data():
    with _readings_lock:
        record = _latest_readings

    if record is None:
        return jsonify({
            "status": "waiting",
            "message": "No sensor readings received yet.",
        }), 200

    return jsonify(record), 200


# Separate storage for actual ESP32 sensor readings.
_latest_esp32_readings = None



@app.post("/esp32-data")
def receive_esp32_data():
    global _latest_esp32_readings

    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({"error": "Send a valid JSON object."}), 400

    required = [
        "distance_cm",
        "light_lux",
        "temperature_c",
        "humidity_percent",
    ]

    readings = {}

    for field in required:
        value = payload.get(field)

        # Allow failed distance or DHT11 readings to be null.
        if value is None and field in (
            "distance_cm",
            "temperature_c",
            "humidity_percent",
        ):
            readings[field] = None
            continue

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return jsonify({"error": f"Invalid numeric field: {field}"}), 400

        if not math.isfinite(value):
            return jsonify({"error": f"Non-finite value: {field}"}), 400

        readings[field] = float(value)

    # Basic validity checks for available readings.
    if readings["distance_cm"] is not None and readings["distance_cm"] < 0:
        return jsonify({"error": "distance_cm cannot be negative."}), 400

    if readings["light_lux"] < 0:
        return jsonify({"error": "light_lux cannot be negative."}), 400

    if readings["temperature_c"] is not None and not -40 <= readings["temperature_c"] <= 80:
        return jsonify({"error": "temperature_c is outside the supported range."}), 400

    if readings["humidity_percent"] is not None and not 0 <= readings["humidity_percent"] <= 100:
        return jsonify({"error": "humidity_percent must be between 0 and 100."}), 400

    record = {
        **readings,
        "received_at": datetime.now(timezone.utc).isoformat(),
    }

    with _readings_lock:
        _latest_esp32_readings = record

    return jsonify({
        "status": "success",
        "message": "ESP32 data received.",
        "readings": record,
    }), 200

@app.get("/latest-esp32")
def latest_esp32_data():
    with _readings_lock:
        record = _latest_esp32_readings

    if record is None:
        return jsonify({
            "status": "waiting",
            "message": "No ESP32 readings received yet.",
        }), 200

    return jsonify(record), 200


if __name__ == "__main__":
    # Local testing only. Do not expose this development server directly
    # to the internet.
    app.run(host="127.0.0.1", port=5001, debug=False)