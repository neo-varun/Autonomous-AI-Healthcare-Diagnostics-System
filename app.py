import time
import joblib
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from realtime.vitals_generator import generate_vitals
from utils.alerts import generate_alerts

st.set_page_config(layout="wide")

model = joblib.load("model/health_model.pkl")

st.title("AI Healthcare Monitoring Dashboard")

heart_rate_history = []
bp_history = []
spo2_history = []

st.subheader("Patient Details")

col1, col2, col3 = st.columns(3)

with col1:

    age = st.slider("Age", 18, 90, 40)

    gender_text = st.selectbox("Gender", ["Male", "Female"])

    bmi = st.slider("BMI", 18.0, 40.0, 24.0)

with col2:

    diabetes_text = st.selectbox("Diabetes", ["No", "Yes"])

    smoking_text = st.selectbox("Smoking", ["No", "Yes"])

with col3:

    hypertension_text = st.selectbox("Hypertension", ["No", "Yes"])

    cholesterol = st.slider("Cholesterol", 120, 320, 180)

gender = 1 if gender_text == "Male" else 0
diabetes = 1 if diabetes_text == "Yes" else 0
smoking = 1 if smoking_text == "Yes" else 0
hypertension = 1 if hypertension_text == "Yes" else 0

live_placeholder = st.empty()
prediction_placeholder = st.empty()
alert_placeholder = st.empty()
graph_placeholder = st.empty()

while True:

    vitals = generate_vitals()

    input_data = pd.DataFrame(
        [
            {
                "age": age,
                "gender": gender,
                "diabetes": diabetes,
                "smoking": smoking,
                "hypertension": hypertension,
                "systolic_bp": vitals["systolic_bp"],
                "diastolic_bp": vitals["diastolic_bp"],
                "heart_rate": vitals["heart_rate"],
                "spo2": vitals["spo2"],
                "temperature": vitals["temperature"],
                "bmi": bmi,
                "cholesterol": cholesterol,
            }
        ]
    )

    prediction = model.predict(input_data)[0]

    risk_map = {0: "Healthy", 1: "Moderate Risk", 2: "High Risk", 3: "Critical"}

    alerts = generate_alerts(vitals, prediction)

    heart_rate_history.append(vitals["heart_rate"])
    bp_history.append(vitals["systolic_bp"])
    spo2_history.append(vitals["spo2"])

    if len(heart_rate_history) > 20:
        heart_rate_history.pop(0)

    if len(bp_history) > 20:
        bp_history.pop(0)

    if len(spo2_history) > 20:
        spo2_history.pop(0)

    with live_placeholder.container():

        st.subheader("Live Vital Signs")

        m1, m2, m3, m4 = st.columns(4)

        m1.metric("Heart Rate", f'{vitals["heart_rate"]} BPM')

        m2.metric("Blood Pressure", f'{vitals["systolic_bp"]}/{vitals["diastolic_bp"]}')

        m3.metric("SpO2", f'{vitals["spo2"]}%')

        m4.metric("Temperature", f'{vitals["temperature"]} °F')

    with prediction_placeholder.container():

        st.subheader(f"Prediction: {risk_map[prediction]}")

    with alert_placeholder.container():

        if len(alerts) > 0:

            for alert in alerts:
                st.error(alert)

        else:

            st.success("No Active Alerts")

    with graph_placeholder.container():

        g1, g2, g3 = st.columns(3)

        with g1:

            hr_fig = go.Figure()

            hr_fig.add_trace(go.Scatter(y=heart_rate_history, mode="lines"))

            hr_fig.update_layout(title="Heart Rate", height=300)

            st.plotly_chart(hr_fig, width="stretch")

        with g2:

            bp_fig = go.Figure()

            bp_fig.add_trace(go.Scatter(y=bp_history, mode="lines"))

            bp_fig.update_layout(title="Blood Pressure", height=300)

            st.plotly_chart(bp_fig, width="stretch")

        with g3:

            spo2_fig = go.Figure()

            spo2_fig.add_trace(go.Scatter(y=spo2_history, mode="lines"))

            spo2_fig.update_layout(title="SpO2", height=300)

            st.plotly_chart(spo2_fig, width="stretch")

    time.sleep(2)
