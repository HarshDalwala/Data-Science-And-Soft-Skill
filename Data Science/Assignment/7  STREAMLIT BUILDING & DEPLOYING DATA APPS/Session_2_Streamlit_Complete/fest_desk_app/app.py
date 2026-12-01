import streamlit as st
import pandas as pd
from pathlib import Path
st.title('Campus Spark Fest – Booking Desk')
events = pd.read_csv(Path(__file__).with_name('events.csv'))
prices = dict(zip(events['Event'], events['Price']))
if 'bookings' not in st.session_state: st.session_state.bookings=[]
with st.sidebar:
    name=st.text_input('Visitor name')
    tickets=st.number_input('Tickets',1,10,1)
    event=st.selectbox('Event',list(prices))
    visitor=st.radio('Visitor type',['Student','Guest'])
    coupons=st.slider('Food coupons',0,5,0)
    add=st.button('Add booking')
amount=tickets*prices[event]; discount=amount*0.1 if visitor=='Student' else 0
food=coupons*40; total=amount-discount+food
for col,label,value in zip(st.columns(4),['Ticket amount','Discount','Coupons','Final total'],[amount,discount,food,total]): col.metric(label,f'₹{value:,.0f}')
if add:
    if name.strip(): st.session_state.bookings.append({'Visitor':name.strip(),'Event':event,'Total':total})
    else: st.warning('Enter a visitor name.')
st.write(pd.DataFrame(st.session_state.bookings))
st.write('Booking count:',len(st.session_state.bookings))
st.write('Grand total: ₹',sum(b['Total'] for b in st.session_state.bookings))

st.download_button("Download bookings CSV", pd.DataFrame(st.session_state.bookings, columns=["Visitor", "Event", "Total"]).to_csv(index=False), "bookings.csv", "text/csv")
