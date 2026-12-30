# Section C - Food Delivery Intelligence Dashboard
import json
from pathlib import Path
import numpy as np, pandas as pd, plotly.express as px, streamlit as st, tensorflow as tf

HERE = Path(__file__).parent
st.set_page_config(page_title="Food Delivery Intelligence", layout="wide")

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(HERE / "demand_model.keras")

def get_model():
    try:
        return load_model()
    except Exception as e:
        st.error(f"Model could not be loaded: {e}")
        st.stop()

def home():
    st.title("Food Delivery Intelligence Dashboard")
    st.write("**Data Explorer**: upload and visualise orders. **Demand Predictor**: live ANN "
             "predictions. **Model Info**: architecture and training history.")

def explorer():
    st.title("Data Explorer")
    file = st.file_uploader("Upload delivery CSV", type="csv")
    if file is None:
        st.warning("Upload delivery_data.csv to continue.")
        return
    try:
        df = pd.read_csv(file)
        df["hour"] = pd.to_datetime(df["order_time"]).dt.hour
        df[["delivery_time_min", "order_value"]] = df[["delivery_time_min", "order_value"]].apply(pd.to_numeric)
        if df.empty or not {"city", "restaurant"} <= set(df.columns):
            raise ValueError("need rows plus city and restaurant columns")
    except Exception as e:
        st.error(f"Invalid file: {e!r}")
        return
    bad = (df["delivery_time_min"] <= 0) | (df["order_value"] < 0)
    if bad.any():
        st.warning(f"Removed {bad.sum()} out-of-range rows.")
        df = df[~bad]
    a, b, c = st.columns(3)
    a.metric("Total Orders", len(df))
    b.metric("Avg Delivery Time (min)", f"{df['delivery_time_min'].mean():.1f}")
    c.metric("Total Revenue (Rs)", f"{df['order_value'].sum():,.0f}")
    st.subheader("Revenue breakdown by city")
    st.dataframe(df.groupby("city")["order_value"].agg(["count", "sum", "mean"]).round(1))
    hourly = df.groupby("hour").size().reset_index(name="orders")
    st.plotly_chart(px.line(hourly, x="hour", y="orders", markers=True, title="Hourly order volume"))
    st.plotly_chart(px.box(df, x="restaurant", y="delivery_time_min",
                           title="Delivery time distribution by restaurant"))

def predictor():
    st.title("Demand Predictor")
    model = get_model()
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    hour = st.slider("Hour of day", 0, 23, 13)
    day = st.selectbox("Day of week", days)
    temp = st.number_input("Temperature (°C)", value=30.0)
    if st.button("Predict Demand"):
        if not 10 <= temp <= 45:
            st.error("Temperature must be between 10 and 45 °C.")
            return
        probs = model.predict(np.array([[hour, days.index(day), temp]], dtype="float32"), verbose=0)[0]
        names = ["Low", "Medium", "High"]
        i = int(probs.argmax())
        show = st.warning if i == 2 else st.success
        show(f"Predicted demand: {names[i]} ({probs[i]:.1%} confidence)")
        st.plotly_chart(px.bar(x=names, y=probs, range_y=[0, 1],
                               labels={"x": "Demand class", "y": "Probability"}))

def info():
    st.title("Model Info")
    model = get_model()
    st.table(pd.DataFrame([{"Layer": l.name, "Type": type(l).__name__,
                            "Output shape": str(l.output.shape),
                            "Parameters": l.count_params()} for l in model.layers]))
    st.metric("Total parameters", f"{model.count_params():,}")
    try:
        h = pd.DataFrame(json.loads((HERE / "history.json").read_text()))
    except Exception as e:
        st.error(f"Training history could not be loaded: {e}")
        return
    h.index = range(1, len(h) + 1)
    for cols, name in [(["accuracy", "val_accuracy"], "Accuracy"), (["loss", "val_loss"], "Loss")]:
        st.plotly_chart(px.line(h[cols], title=f"Training history: {name}",
                                labels={"index": "Epoch", "value": name, "variable": "Series"}))

pages = {"Home": home, "Data Explorer": explorer, "Demand Predictor": predictor, "Model Info": info}
pages[st.sidebar.radio("Navigate", list(pages))]()
