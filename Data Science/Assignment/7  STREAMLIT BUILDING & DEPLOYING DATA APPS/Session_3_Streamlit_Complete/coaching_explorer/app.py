import streamlit as st
import pandas as pd
st.title('Ahmedabad Coaching Marks Explorer')
uploaded_file=st.file_uploader('Upload CSV',type=['csv'])
if uploaded_file is None:
    st.info('Upload a CSV to begin.'); st.stop()
try: df=pd.read_csv(uploaded_file)
except Exception as e: st.error(str(e)); st.stop()
required={'batch','attendance_pct','fees_paid'}
missing=required-set(df.columns)
if missing: st.error('Missing columns: '+', '.join(sorted(missing))); st.stop()
n=st.number_input('Preview rows',5,50,10)
st.write(df.head(n)); st.write(f'{len(df)} rows, {len(df.columns)} columns')
batch=st.selectbox('Batch',['All','Morning','Evening','Weekend'])
minimum=st.slider('Minimum attendance',50,100,50)
fees=st.radio('Fees paid',['All','Yes','No'])
mask=df.attendance_pct>=minimum
if batch!='All': mask &= df.batch==batch
if fees!='All': mask &= df.fees_paid==fees
filtered=df.loc[mask]
st.write(filtered); st.write(f'Showing {len(filtered)} of {len(df)} students')
