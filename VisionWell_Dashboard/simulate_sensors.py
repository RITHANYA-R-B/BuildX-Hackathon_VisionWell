
import random
import time
import requests

SENSOR_URL = "http://127.0.0.1:5001/sensor-data"
INTERVAL_SECONDS = 5

def generate_sensor_reading():
    """Generate realistic-looking sample workspace readings."""
    return {
        "distance_cm": round(random.uniform(35, 85), 1),
        "light_lux": round(random.uniform(150, 900), 1),
        "temperature_c": round(random.uniform(19, 30), 1),
        "humidity_percent": round(random.uniform(25, 70), 1),
        "co2_ppm": round(random.uniform(450, 1400), 1),
    }

def main():
    print("VisionWell sensor simulation started.")
    print("Sending sample readings every 5 seconds.")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            reading = generate_sensor_reading()

            try:
                response = requests.post(
                    SENSOR_URL,
                    json=reading,
                    timeout=3,
                )
                response.raise_for_status()

                print(
                    f"Sent successfully | "
                    f"Distance: {reading['distance_cm']} cm | "
                    f"Light: {reading['light_lux']} lux | "
                    f"Temperature: {reading['temperature_c']} °C | "
                    f"Humidity: {reading['humidity_percent']}% | "
                    f"CO2: {reading['co2_ppm']} ppm"
                )

            except requests.RequestException as error:
                print(f"Could not send readings: {error}")
                print("Check that sensor_receiver.py is running.")

            time.sleep(INTERVAL_SECONDS)

    except KeyboardInterrupt:
        print("\nVisionWell sensor simulation stopped.")

if __name__ == "__main__":
    main()
