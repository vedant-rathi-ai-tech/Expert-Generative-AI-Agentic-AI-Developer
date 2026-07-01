import streamlit as st
import os  
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

import os
os.environ['GEMINI_API_KEY'] = os.getenv('GEMINI_API_KEY')

import google.generativeai as genai
genai.configure(api_key=os.environ['GEMINI_API_KEY'])

# Function to load google model and get response

def get_gemini_response(input,image):
    model = genai.GenerativeModel('models/gemini-3-flash-preview')
    
    if input!="":
        response = model.generate_content([input,image])
    else :
        response = model.generate_content(image)
        
    return response.text

# Initialize our streamlit app

st.set_page_config(page_title='Image - Text Generator')

st.header('GEMINI Image -> Text App')

input = st.text_input('Input Prompt :',key = 'input')
uploaded_file = st.file_uploader('Choose an image...', type = ['jpg','jpeg','png'])
image = ""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption = 'Uploaded Image', use_container_width= True)

submit = st.button('Generate')

if submit:
    response = get_gemini_response(input,image)
    st.subheader('Response')
    st.write(response)