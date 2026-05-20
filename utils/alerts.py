def generate_alerts(vitals, risk):

    alerts = []

    if vitals["spo2"] < 90:
        alerts.append("Critical Oxygen Level")

    if vitals["heart_rate"] > 120:
        alerts.append("High Heart Rate")

    if vitals["systolic_bp"] > 180:
        alerts.append("Hypertensive Crisis")

    if vitals["temperature"] > 102:
        alerts.append("High Fever")

    if risk == 3:
        alerts.append("Critical Patient Risk")

    return alerts
