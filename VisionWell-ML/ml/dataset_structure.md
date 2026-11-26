# VisionWell — Dataset Structure

## Purpose

The dataset will contain viewing-condition and environmental parameters
used to train a prototype Decision Tree classification model.

Each row represents one environmental and viewing-condition scenario.

## Input Features

| Feature | Column Name | Unit | Data Type |
|---|---|---|---|
| Viewing distance | distance_cm | cm | Float |
| Ambient light intensity | light_lux | lux | Float |
| Temperature | temperature_c | °C | Float |
| Humidity | humidity_percent | % | Float |
| CO₂ concentration | co2_ppm | ppm | Float |

## Target Column

| Column | Description |
|---|---|
| risk_level | Prototype risk category |

## Target Classes

- Low Risk
- Moderate Risk
- High Risk

## Proposed CSV Columns

timestamp,
distance_cm,
light_lux,
temperature_c,
humidity_percent,
co2_ppm,
risk_level

## Important Note

The risk labels must be documented clearly. If labels are generated using
literature-based thresholds or predefined rules, they must be identified as
prototype labels and not as clinically validated eye-strain measurements.