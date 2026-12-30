# Section B - Task 4: Streamlit Deep Learning Inference App
from pathlib import Path
import numpy as np, plotly.express as px, streamlit as st, tensorflow as tf

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(Path(__file__).parent / "demand_model.keras")

st.title("Demand Predictor")
try:
    model = load_model()
except Exception as e:
    st.error(f"Model could not be loaded. Run task3_train.py first. Details: {e}")
    st.stop()

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
hour = st.slider("Hour of day", 0, 23, 13)
day = st.selectbox("Day of week", days)
temp = st.number_input("Temperature (°C)", 10.0, 45.0, 30.0)
if st.button("Predict Demand"):
    x = np.array([hour, days.index(day), temp], dtype="float32").reshape(1, 3)
    probs = model.predict(x, verbose=0)[0]
    names = ["Low", "Medium", "High"]
    i = int(probs.argmax())
    show = st.warning if names[i] == "High" else st.success
    show(f"Predicted demand: {names[i]} ({probs[i]:.1%} confidence)")
    st.plotly_chart(px.bar(x=names, y=probs, range_y=[0, 1],
                           labels={"x": "Demand class", "y": "Probability"}))
