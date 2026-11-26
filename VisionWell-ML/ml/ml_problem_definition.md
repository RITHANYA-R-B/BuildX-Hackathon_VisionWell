# VisionWell — ML Problem Definition

## Project
VisionWell — Predictive Edge-AI Assistant for Digital Eye & Cognitive Wellness

## Objective
Develop a lightweight Decision Tree classification model that estimates
experimental digital-wellness risk using viewing-condition and environmental
parameters.

## Input Features
1. Viewing distance — cm
2. Ambient light intensity — lux
3. Temperature — °C
4. Humidity — %
5. CO₂ concentration — ppm

## Output
The model predicts one of three prototype risk categories:

- Low Risk
- Moderate Risk
- High Risk

## Intended Use
The prediction is intended to demonstrate an experimental environmental
wellness-monitoring workflow using simulated sensor inputs.

## Current Limitations
- Physical sensors are not currently integrated.
- The current dataset may use simulated or literature-derived values.
- The model is not clinically validated.
- The model does not diagnose eye strain or any medical condition.
- Real-world performance requires future testing with measured sensor data
  and appropriate human-subject validation.