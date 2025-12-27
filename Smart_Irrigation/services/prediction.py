from model import predict

def irrigation_decision(soil, temp, hum, rain):
    if rain > 5:
        return "🌧️ Rain expected → No irrigation"
    if soil > 60:
        return "✅ Soil moisture sufficient"
    water = predict(soil, temp, hum, rain)
    return f"💧 Irrigate with {round(water,2)} liters"
