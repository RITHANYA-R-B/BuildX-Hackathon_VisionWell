# VisionWell — Prototype Labeling Rules

## Purpose

These rules assign experimental risk categories to simulated environmental
and viewing-condition data.

The labels are intended only for demonstrating the ML pipeline.

They do not represent clinically validated eye-strain or medical-risk labels.

---

## 1. Viewing Distance

| Distance | Condition Score |
|---|---:|
| 50 cm or more | 0 |
| 35–49 cm | 1 |
| Below 35 cm | 2 |

---

## 2. Ambient Light

| Light Level | Condition Score |
|---|---:|
| 300–1000 lux | 0 |
| 150–299 lux or 1001–1500 lux | 1 |
| Below 150 lux or above 1500 lux | 2 |

---

## 3. Temperature

| Temperature | Condition Score |
|---|---:|
| 20–27 °C | 0 |
| 18–19 °C or 28–30 °C | 1 |
| Below 18 °C or above 30 °C | 2 |

---

## 4. Humidity

| Humidity | Condition Score |
|---|---:|
| 40–60% | 0 |
| 30–39% or 61–70% | 1 |
| Below 30% or above 70% | 2 |

---

## 5. CO₂ Concentration

| CO₂ Level | Condition Score |
|---|---:|
| Below 800 ppm | 0 |
| 800–1200 ppm | 1 |
| Above 1200 ppm | 2 |

---

## Total Score

Add the five condition scores.

| Total Score | Prototype Risk Label |
|---|---|
| 0–2 | Low Risk |
| 3–5 | Moderate Risk |
| 6–10 | High Risk |

## Important Limitation

These thresholds and labels are prototype assumptions used to generate
training data. They must not be described as clinically validated measures
of eye strain, cognitive fatigue, or medical risk.