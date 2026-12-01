def classify_temperature(temperature):
    if temperature < 0:
        return "Below freezing"
    elif 0 <= temperature <= 30:
        return "Normal range"
    else:
        return "Hot"