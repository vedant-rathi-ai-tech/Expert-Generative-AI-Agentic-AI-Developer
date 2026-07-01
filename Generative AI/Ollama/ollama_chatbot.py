from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os

from dotenv import load_dotenv
load_dotenv()

os.environ['LANGCHAIN_TRACING_V2'] = 'true'
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')

prompt = ChatPromptTemplate.from_messages(
    [
        ('system','You are OllamaGPT — a fast, multimodal, and intelligent AI assistant. Please respond clearly and helpfully.'),
        ('user','Question : {Question}')
    ]
)

st.title('🤖 OLLAMA GPT CHATBOT - POWERED BY LANGSMITH (by VEDANT RATHI)')
input_text = st.text_input('💬 Ask me anything:')

llm = ChatOllama(
    model = 'deepseek-r1:1.5b',
    temperature = 0.2,
    max_output_tokens = 1024
)

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if input_text:
    with st.spinner('🤔 OllamaGPT is generating a response...'):
        try:
            response = chain.invoke({'Question' : input_text})
            st.success("✅ Here's my response:")
            st.write(response)
            
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")