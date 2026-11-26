
import json
import time

import requests
import serial

PORT = "COM7"
BAUD_RATE = 115200
RECEIVER_URL = "http://127.0.0.1:5001/esp32-data"


def main():
    try:
        with serial.Serial(PORT, BAUD_RATE, timeout=3) as esp32:
            time.sleep(2)
            print(f"Connected to ESP32 on {PORT}")

            while True:
                line = esp32.readline().decode(
                    "utf-8", errors="replace"
                ).strip()

                if not line:
                    continue

                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue

                try:
                    response = requests.post(
                        RECEIVER_URL,
                        json=data,
                        timeout=3,
                    )
                    if response.status_code == 201:
                        print(
                            "Sent successfully:",
                            data.get("risk_status"),
                            data.get("received_at", ""),
                        )
                    else:
                        print("Receiver rejected data:", response.text)

                except requests.RequestException as exc:
                    print("Receiver connection error:", exc)

    except serial.SerialException as exc:
        print("Serial connection error:", exc)
        print("Check COM4 and close Arduino Serial Monitor.")
    except KeyboardInterrupt:
        print("\nStopped reading ESP32 data.")


if __name__ == "__main__":
    main()
