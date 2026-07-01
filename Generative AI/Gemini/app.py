import streamlit as st
import os
import pathlib
import textwrap
from IPython.display import display,Markdown
from dotenv import load_dotenv

load_dotenv()


import os
os.environ['GEMINI_API_KEY'] = os.getenv('GEMINI_API_KEY')

import google.generativeai as genai
genai.configure(api_key=os.environ['GEMINI_API_KEY'])

# Function to load gemini model and get response

def get_gemini_response(question):
    model = genai.GenerativeModel('models/gemini-3.1-flash-lite-preview')
    response = model.generate_content(question)
    return response.text

# Initialize our streamlit app

st.set_page_config(page_title='GEMINI LLM APP')

st.header('GEMINI AI BOT Application')

input = st.text_input('Input:',key = 'input')

submit = st.button('Generate Response')

# If button is clicked 

if submit :
    response = get_gemini_response(input)
    st.subheader('Response')
    st.write(response)