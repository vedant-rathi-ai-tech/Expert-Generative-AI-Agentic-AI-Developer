import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


os.environ['GEMINI_API_KEY'] = os.getenv('GEMINI_API_KEY')
genai.configure(api_key=os.environ['GEMINI_API_KEY'])

model = genai.GenerativeModel('models/gemini-3.1-flash-lite-preview')
chat = model.start_chat(history=[])

def get_gemini_response(question):
    response = chat.send_message(question)
    return response

# Streamlit app
st.set_page_config(page_title="Gemini QA Chat", page_icon="🤖")

st.header("Gemini QA Chat")

# Initialize session state for chat history if it doesn't exist
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []
    
input = st.text_input("Ask a question :", key="input")
submit = st.button("Submit")

if submit and input:
    response=get_gemini_response(input)
    # Add user query and response to session state chat history
    st.session_state['chat_history'].append(("You", input))
    st.subheader("The Response is")
    st.write(response.text)
    st.session_state['chat_history'].append(("Bot", response.text))
st.subheader("The Chat History is")
    
for role, text in st.session_state['chat_history']:
    st.write(f"{role}: {text}")