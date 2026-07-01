import streamlit as st
import ollama

# Page Configuration
st.set_page_config(
    page_title="Kimi-K2: Ollama Integration",
    page_icon="🤖",
    layout="centered",
)

st.title('🤖 Kimi (Moonshot) AI Chatbot')
st.caption('Inference using Ollama')

# Session state to store conversation history
if 'messages' not in st.session_state:
    st.session_state.messages = []
    
# Show History
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(msg['content'])

# User Input
prompt = st.chat_input("Ask something...")

if prompt:
    # User message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        response = ollama.chat(
            # model = 'kimi-k2:1t-cloud' or 'kimi-k2.5:cloud' not working, but 'gemma3:270m' is working
            model="gemma3:270m",
            messages=st.session_state.messages,
            stream=True
        )
        
        for chunk in response:  
            if "message" in chunk and "content" in chunk["message"]:
                token = chunk['message']['content']
                full_response += token
                placeholder.markdown(full_response)

    # Append assistant response to session state
    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )