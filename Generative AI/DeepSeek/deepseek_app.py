from langchain_core.prompts import ChatPromptTemplate
#from langchain_community.llms import Ollama
from langchain_ollama import OllamaLLM    
import streamlit as st

# Set the app title
st.title("DeepSeek: A Generative AI Search Engine")

# Define the prompt template
template = 'You are a helpful assistant that provides concise and accurate answers to user queries. Please answer the following question:{prompt}'

# Create the prompt template using the given template
prompt = ChatPromptTemplate.from_template(template)

# Initialize the LLM Model
model = OllamaLLM(model = 'deepseek-r1:1.5b')

# Create the chain using prompt and model
chain = prompt | model

# Use text_input to get user query
question = st.text_input("Enter your question:")

# If the user has entered a question,format the prompt and get the answer from the chain
if question:
    try:
        response = chain.invoke(input = {'prompt': question})
        st.write(response)
    except Exception as e:
        st.error(f"Error occurred: {e}")