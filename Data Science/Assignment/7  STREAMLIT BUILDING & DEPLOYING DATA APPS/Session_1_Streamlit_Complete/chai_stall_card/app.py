import streamlit as st
import datetime
st.title('Surat Chai Corner')
st.header('Menu')
st.markdown("""
- **Masala Chai — ₹22**
- **Ginger Chai — ₹25**
- Elaichi Chai — ₹25
- Black Tea — ₹15
- Bun Maska — ₹35
- Khari — ₹20
- Samosa — ₹25
""")
st.write('Opening hours: 7 AM to 9 PM')
st.write('Last updated:', datetime.datetime.now().strftime('%H:%M:%S'))
st.caption('Freshly brewed every day')
