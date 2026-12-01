import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
st.title('Two-Wheeler Price Prediction')
@st.cache_resource
def load(): return joblib.load(Path(__file__).parent/'two_wheeler_model.pkl')
try: model=load()
except FileNotFoundError: st.error('Model missing. Run train_model.py first.'); st.stop()
with st.form('estimate'):
    age=st.number_input('Age (years)',1,12,3)
    km=st.number_input('Kilometres driven',0,90000,15000,step=500)
    cc=st.selectbox('Engine cc',[100,110,125,150,200,350],index=3)
    owners=st.radio('Owners',[1,2,3]); submit=st.form_submit_button('Estimate price')
if submit:
    if age>5 and km<5000: st.error('Unusual mileage for vehicle age.'); st.stop()
    X=pd.DataFrame([[age,km,cc,owners]],columns=['age_years','km_driven','engine_cc','owners'])
    price=round(model.predict(X)[0]/100)*100
    st.success(f'Estimated price: Rs {price:,.0f}')
    low,high=np.percentile([tree.predict(X.to_numpy())[0] for tree in model.estimators_],[10,90])
    st.write(f'Likely range (tree prediction percentiles): Rs {low:,.0f} – Rs {high:,.0f}')
