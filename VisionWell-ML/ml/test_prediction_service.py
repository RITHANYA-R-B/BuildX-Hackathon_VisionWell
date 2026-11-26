from prediction_service import predict_risk


result = predict_risk(
    distance_cm=45,
    light_lux=1100,
    temperature_c=25,
    humidity_percent=50,
    co2_ppm=1000
)


print("Predicted Risk:", result["risk_level"])

print("\nProbabilities:")

for risk_level, probability in result["probabilities"].items():
    print(f"{risk_level}: {probability}%")

print("\nInput Data:")
print(result["input_data"])