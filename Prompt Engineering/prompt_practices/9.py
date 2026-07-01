import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

def generate_response(query):
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    model = "gemma-4-26b-a4b-it"
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=f"""{query}"""),],
        ),
    ]
    tools = [types.Tool(googleSearch=types.GoogleSearch()),]
    
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="HIGH",),
        tools=tools,
    )
    text = ""
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        if chunk.text:
            text+= chunk.text
    return text

# Streamlit app
st.title("Google Gemini API with Streamlit")
user_input = st.text_input("Enter your query:")

if st.button("Generate Response"):
    if user_input:
        with st.spinner("Generating response..."):
                response = generate_response(user_input)
                st.write("Response:", response)
    else:
        st.warning('Please enter a prompt before generating a response.')