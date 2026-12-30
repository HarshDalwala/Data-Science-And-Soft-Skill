# Section B - Task 1: Delivery Summary Dashboard
import pandas as pd
import streamlit as st

st.title("Delivery Summary Dashboard")
file = st.file_uploader("Upload delivery CSV", type="csv")
if file is None:
    st.info("Please upload delivery data (for example delivery_data.csv).")
    st.stop()
try:
    df = pd.read_csv(file)
except Exception as e:
    st.error(f"Could not read the CSV: {e}")
    st.stop()
missing = {"city", "restaurant", "delivery_time_min", "order_value"} - set(df.columns)
if missing or df.empty:
    st.error(f"File is empty or missing columns: {', '.join(sorted(missing))}")
    st.stop()

city = st.sidebar.selectbox("City", sorted(df["city"].dropna().unique()))
data = df[df["city"] == city]
c1, c2, c3 = st.columns(3)
c1.metric("Total Orders", len(data))
c2.metric("Avg Delivery Time (min)", f"{data['delivery_time_min'].mean():.1f}")
c3.metric("Total Revenue (Rs)", f"{data['order_value'].sum():,.0f}")
st.subheader(f"Orders per restaurant: {city}")
st.bar_chart(data["restaurant"].value_counts())
