import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


# -----------------------------
# Risk scoring functions
# -----------------------------

def distance_score(distance_cm):
    if distance_cm >= 50:
        return 0
    elif distance_cm >= 35:
        return 1
    else:
        return 2


def light_score(light_lux):
    if 300 <= light_lux <= 1000:
        return 0
    elif 150 <= light_lux < 300 or 1000 < light_lux <= 1500:
        return 1
    else:
        return 2


def temperature_score(temperature_c):
    if 20 <= temperature_c <= 27:
        return 0
    elif 18 <= temperature_c < 20 or 27 < temperature_c <= 30:
        return 1
    else:
        return 2


def humidity_score(humidity_percent):
    if 40 <= humidity_percent <= 60:
        return 0
    elif 30 <= humidity_percent < 40 or 60 < humidity_percent <= 70:
        return 1
    else:
        return 2


def co2_score(co2_ppm):
    if co2_ppm < 800:
        return 0
    elif co2_ppm <= 1200:
        return 1
    else:
        return 2


# -----------------------------
# Calculate total risk score
# -----------------------------

def calculate_total_score(row):
    total_score = 0

    total_score += distance_score(row["distance_cm"])
    total_score += light_score(row["light_lux"])
    total_score += temperature_score(row["temperature_c"])
    total_score += humidity_score(row["humidity_percent"])
    total_score += co2_score(row["co2_ppm"])

    return total_score


# -----------------------------
# Convert score into risk label
# -----------------------------

def assign_risk_label(total_score):
    if total_score <= 2:
        return "Low Risk"
    elif total_score <= 5:
        return "Moderate Risk"
    else:
        return "High Risk"


# -----------------------------
# Generate one random candidate
# -----------------------------

def generate_candidate(timestamp):
    row = {
        "timestamp": timestamp,
        "distance_cm": round(random.uniform(20, 80), 2),
        "light_lux": round(random.uniform(50, 1800), 2),
        "temperature_c": round(random.uniform(15, 35), 2),
        "humidity_percent": round(random.uniform(20, 85), 2),
        "co2_ppm": round(random.uniform(400, 2000), 2)
    }

    total_score = calculate_total_score(row)
    row["risk_level"] = assign_risk_label(total_score)

    return row


# -----------------------------
# Generate a row for a target class
# -----------------------------

def generate_row_for_target(timestamp, target_risk):
    while True:
        row = generate_candidate(timestamp)

        if row["risk_level"] == target_risk:
            return row


# -----------------------------
# Main dataset generation
# -----------------------------

def generate_dataset():
    random.seed(42)

    output_path = Path(__file__).parent.parent / "data" / "simulated_sensor_data.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    target_labels = (
        ["Low Risk"] * 333
        + ["Moderate Risk"] * 334
        + ["High Risk"] * 333
    )

    random.shuffle(target_labels)

    start_time = datetime.now()
    dataset = []

    for index, target_risk in enumerate(target_labels):
        timestamp = start_time + timedelta(minutes=index)

        row = generate_row_for_target(
            timestamp=timestamp.isoformat(),
            target_risk=target_risk
        )

        dataset.append(row)

    df = pd.DataFrame(dataset)

    df.to_csv(output_path, index=False)

    print("Balanced dataset generated successfully.")
    print(f"Saved to: {output_path}")
    print("\nRisk-level distribution:")
    print(df["risk_level"].value_counts())


if __name__ == "__main__":
    generate_dataset()