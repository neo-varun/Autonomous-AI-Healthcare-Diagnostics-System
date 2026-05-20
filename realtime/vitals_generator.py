import random


def generate_vitals():
    systolic_bp = random.randint(100, 200)
    diastolic_bp = random.randint(60, 130)
    heart_rate = random.randint(55, 150)
    spo2 = random.randint(80, 100)
    temperature = round(random.uniform(96, 104), 1)

    return {
        "systolic_bp": systolic_bp,
        "diastolic_bp": diastolic_bp,
        "heart_rate": heart_rate,
        "spo2": spo2,
        "temperature": temperature,
    }
