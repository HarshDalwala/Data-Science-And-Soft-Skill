# Section B - Task 2: Delivery Time Prediction UI
from pathlib import Path
import joblib
import numpy as np
import streamlit as st

@st.cache_resource
def load_model():
    return joblib.load(Path(__file__).parent / "delivery_model.pkl")

st.title("Delivery Time Predictor")
try:
    model = load_model()
except Exception as e:
    st.error(f"Model could not be loaded: {e}")
    st.stop()

distance = st.slider("Distance (km)", 1, 50, 5)
value = st.number_input("Order value (Rs)", min_value=0.0, value=300.0, step=50.0)
times = ["Morning", "Afternoon", "Evening", "Night"]
tod = st.selectbox("Time of day", times)
if st.button("Predict Delivery Time"):
    try:
        if value <= 0:
            raise ValueError("Order value must be greater than 0.")
        pred = model.predict(np.array([[distance, value, times.index(tod)]]))[0]
        st.success(f"Estimated delivery time: {pred:.0f} minutes")
    except ValueError as e:
        st.error(f"Invalid input: {e}")
