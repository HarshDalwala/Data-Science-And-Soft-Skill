import streamlit as st
st.title('Campus Spark Fest')
name = st.text_input('Visitor name')
tickets = st.number_input('Tickets', 1, 10, 1)
prices = {'Dance Night':300,'Hackathon':200,'Quiz League':100,'Open Mic':150}
event = st.selectbox('Event', list(prices))
st.metric('Ticket amount', f'₹{tickets * prices[event]:,.0f}')
