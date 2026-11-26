# Exploratory Data Analysis Findings

## Dataset Overview

- Total samples: 1000
- Total columns: 7
- Dataset type: Synthetic sensor dataset
- Target variable: risk_level

## Features Analyzed

1. distance_cm
2. light_lux
3. temperature_c
4. humidity_percent
5. co2_ppm

## Initial Observations

- The dataset contains five numerical input features.
- The target variable contains three risk categories.
- The dataset is designed to have a balanced distribution of risk classes.
- Feature values were generated within predefined simulation ranges.
- Risk labels were assigned using predefined scoring rules.

## Graphs Generated

- Risk-level distribution
- Individual feature distributions
- Feature boxplots by risk level
- Feature correlation heatmap

## Limitations

- The data is synthetically generated.
- The dataset is not collected from real sensors.
- The risk labels are based on predefined prototype rules.
- The model results should not be interpreted as medical diagnosis.


## Initial Machine Learning Model Evaluation

### Model Used

Decision Tree Classifier

- Maximum depth: 10
- Training samples: 800
- Testing samples: 200

### Results

- Training accuracy: 99.50%
- Testing accuracy: 75.50%

### Observations

- The model learned the training data very effectively.
- The difference between training and testing accuracy indicates possible overfitting.
- Low Risk and High Risk achieved better F1-scores than Moderate Risk.
- Moderate Risk was frequently confused with Low Risk and High Risk.
- Further model tuning is required before considering deployment.

### Limitation

The model was trained and evaluated using synthetic data generated from predefined scoring rules. These results do not represent clinical or medical accuracy.SS

## Manual Prediction Testing

A prediction script was created using the saved Decision Tree model.

### Input Features

- Viewing distance
- Ambient light
- Temperature
- Humidity
- CO2 level

### Testing Method

Sensor values were manually entered because physical sensors are not currently connected.

### Purpose

The script demonstrates how the trained model can receive sensor-like input and produce a predicted risk category.

### Limitation

Manual testing does not represent real-time sensor validation or clinical evaluation.

## Feature Importance Analysis

Feature importance was extracted from the trained Decision Tree model.

The feature importance values represent the relative contribution of each input feature to the model's decision-making process.

The analysis helps identify which environmental parameters are most influential in the current synthetic dataset.

The results should be interpreted carefully because:

- The dataset is synthetically generated.
- The labels are based on predefined rule-based thresholds.
- Feature importance does not prove medical or physiological causation.
- The results may change when real-world data is introduced.

## Feature Importance Analysis

Feature importance was extracted from the final trained Decision Tree model.

| Rank | Feature | Importance |
|---|---|---:|
| 1 | temperature_c | 0.238137 |
| 2 | humidity_percent | 0.215185 |
| 3 | co2_ppm | 0.208227 |
| 4 | distance_cm | 0.170016 |
| 5 | light_lux | 0.168434 |

In the current model, temperature had the highest feature-importance value, followed by humidity and CO2 concentration.

These values indicate how the Decision Tree used the features during prediction. They do not establish medical causation or clinical importance.

The results are specific to the current synthetic dataset and rule-based labeling system. Feature importance may change when real-world data is introduced.