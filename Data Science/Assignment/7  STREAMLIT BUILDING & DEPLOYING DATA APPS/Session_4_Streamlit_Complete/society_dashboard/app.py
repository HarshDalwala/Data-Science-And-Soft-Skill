import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
st.title('Society Electricity Dashboard')
@st.cache_data
def load(): return pd.read_csv(Path(__file__).parent/'society_power.csv',parse_dates=['month'])
df=load(); column=st.selectbox('Measure',['units_kwh','bill_inr']); block=st.radio('Block',['All','A','B','C','D'],horizontal=True)
view=df if block=='All' else df.loc[df.block==block]
colors=dict(zip('ABCD',['#3366cc','#dc3912','#109618','#990099']))
labels={'month':'Month','block':'Block','units_kwh':'Units (kWh)','bill_inr':'Bill (INR)'}
st.plotly_chart(px.line(view,x='month',y=column,color='block',title='Monthly electricity trends',labels=labels,color_discrete_map=colors))
st.subheader('Total units per block')
totals=df.groupby('block',as_index=False).units_kwh.sum().sort_values('units_kwh',ascending=False)
st.plotly_chart(px.bar(totals,x='block',y='units_kwh',color='block',title='Total electricity by block',labels=labels,color_discrete_map=colors))
st.subheader('Society-wide monthly consumption'); st.area_chart(df.groupby('month').units_kwh.sum())

st.subheader('Native Streamlit bar chart – total units per block')
st.bar_chart(df.groupby('block').units_kwh.sum())
