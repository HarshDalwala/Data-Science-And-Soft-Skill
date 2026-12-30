import streamlit as st
from PIL import Image
from inference import load_model,predict_image
st.title('Vehicle classifier')
model=st.cache_resource(load_model)()
f=st.file_uploader('Upload a vehicle image',type=['png','jpg','jpeg'])
if f:
 im=Image.open(f).convert('RGB');st.image(im);label,p=predict_image(im,model);st.write(label, f'{p[label]:.1%}');st.bar_chart(p)
