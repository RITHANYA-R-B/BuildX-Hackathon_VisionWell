
from notification_service import get_alerts, get_new_alerts

# All values are within the configured comfort ranges.
normal_readings = {
    "distance_cm": 60,
    "light_lux": 500,
    "temperature_c": 24,
    "humidity_percent": 45,
    "co2_ppm": 700,
}

# CO2 and viewing distance are outside the configured ranges.
warning_readings = {
    "distance_cm": 40,
    "light_lux": 500,
    "temperature_c": 24,
    "humidity_percent": 45,
    "co2_ppm": 1200,
}

assert get_alerts(normal_readings) == []

alerts = get_alerts(warning_readings)
assert len(alerts) == 2

new_alerts, active_features = get_new_alerts(alerts, set())
assert len(new_alerts) == 2

# Rechecking the same active conditions should not create new alerts.
new_alerts_again, _ = get_new_alerts(alerts, active_features)
assert len(new_alerts_again) == 0

print("All notification service tests passed!")