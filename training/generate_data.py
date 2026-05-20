import os
import pandas as pd
import numpy as np
import random

os.makedirs("data", exist_ok=True)

np.random.seed(42)

rows = 5000

data = []

for _ in range(rows):
    age = random.randint(18, 90)
    gender = random.randint(0, 1)
    diabetes = random.randint(0, 1)
    smoking = random.randint(0, 1)
    hypertension = random.randint(0, 1)

    systolic_bp = random.randint(100, 200)
    diastolic_bp = random.randint(60, 130)
    heart_rate = random.randint(55, 150)
    spo2 = random.randint(80, 100)
    temperature = round(random.uniform(96, 104), 1)
    bmi = round(random.uniform(18, 40), 1)
    cholesterol = random.randint(120, 320)

    risk_score = 0

    if age > 60:
        risk_score += 1

    if diabetes == 1:
        risk_score += 1

    if smoking == 1:
        risk_score += 1

    if hypertension == 1:
        risk_score += 1

    if systolic_bp > 160:
        risk_score += 2

    if heart_rate > 120:
        risk_score += 2

    if spo2 < 90:
        risk_score += 3

    if temperature > 101:
        risk_score += 1

    if cholesterol > 240:
        risk_score += 1

    if risk_score <= 2:
        risk = 0
    elif risk_score <= 4:
        risk = 1
    elif risk_score <= 7:
        risk = 2
    else:
        risk = 3

    data.append(
        [
            age,
            gender,
            diabetes,
            smoking,
            hypertension,
            systolic_bp,
            diastolic_bp,
            heart_rate,
            spo2,
            temperature,
            bmi,
            cholesterol,
            risk,
        ]
    )

columns = [
    "age",
    "gender",
    "diabetes",
    "smoking",
    "hypertension",
    "systolic_bp",
    "diastolic_bp",
    "heart_rate",
    "spo2",
    "temperature",
    "bmi",
    "cholesterol",
    "risk",
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("data/synthetic_patients.csv", index=False)

print(df.head())
