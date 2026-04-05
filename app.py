import streamlit as st
import numpy as np
import joblib
from tensorflow.keras.models import load_model

model = load_model("soh_lstm_model.h5")
scaler_X = joblib.load("scaler_X.pkl")
scaler_y = joblib.load("scaler_y.pkl")

st.title("🔋 Battery SOH Prediction")

cycle = st.number_input("Cycle", value=100)
voltage = st.number_input("Voltage", value=3.7)
current = st.number_input("Current", value=1.5)
temperature = st.number_input("Temperature", value=25.0)
capacity = st.number_input("Capacity", value=2.5)

if st.button("Predict"):
    input_data = np.array([[cycle, voltage, current, temperature, capacity]])
    input_scaled = scaler_X.transform(input_data)

    time_steps = 10
    input_seq = np.repeat(input_scaled, time_steps, axis=0)
    input_seq = input_seq.reshape(1, time_steps, input_scaled.shape[1])

    pred = model.predict(input_seq)
    soh = scaler_y.inverse_transform(pred)

    st.success(f"SOH: {soh[0][0]:.2f}")
