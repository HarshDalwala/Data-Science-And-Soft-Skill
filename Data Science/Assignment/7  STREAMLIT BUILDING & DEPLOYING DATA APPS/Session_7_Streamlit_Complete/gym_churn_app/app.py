import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from pathlib import Path
st.set_page_config(layout='wide')
p=Path(__file__).parent
@st.cache_resource
def load_model(): return joblib.load(p/'gym_churn_model.joblib')
@st.cache_data
def load_data(): return pd.read_csv(p/'gym_members.csv')
st.title('Gym Customer Churn Prediction')
with st.sidebar:
    age=st.number_input('Age',18,60,30); visits=st.slider('Visits per week',0,7,3); months=st.slider('Months active',1,36,12); fee=st.selectbox('Monthly fee (INR)',[800,1200,1800])
check,overview=st.tabs(['Check a member','Gym overview'])
with check:
    X=pd.DataFrame([[age,visits,months,fee]],columns=['age','visits_per_week','months_active','monthly_fee_inr'])
    risk=load_model().predict_proba(X)[0,1]; st.metric('Churn risk',f'{risk:.1%}')
    if risk<.3: st.success('Low churn risk')
    else: st.error('Elevated churn risk')
with overview:
    df=load_data(); a,b=st.columns(2)
    rates=df.groupby('monthly_fee_inr',as_index=False).churned.mean()
    a.plotly_chart(px.bar(rates,x='monthly_fee_inr',y='churned',title='Churn rate by fee',labels={'monthly_fee_inr':'Monthly fee (INR)','churned':'Churn rate'}))
    b.plotly_chart(px.histogram(df,x='visits_per_week',color=df.churned.astype(str),title='Visits by churn status',labels={'visits_per_week':'Visits per week','color':'Churned'}))
