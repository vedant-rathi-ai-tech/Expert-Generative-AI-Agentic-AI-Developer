import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress TensorFlow warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'  # Suppress oneDNN warnings

import warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore', message='.*sparse_softmax_cross_entropy.*')

import streamlit as st
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent,AgentType
from langchain.chat_models import ChatOllama
from langchain_classic.memory import ConversationBufferMemory

# Load Open-Source LLM via Ollama
llm = ChatOllama(model = 'deepseek-r1:1.5b')

# ✅ Tools (Web Search)
search_tool = DuckDuckGoSearchRun()

# ✅ Stock Market News Agent
news_agent = create_agent(
    tools=[search_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    memory=ConversationBufferMemory(),
    verbose=True,
)

# ✅ Company Insights Agent
company_agent = create_agent(
    tools=[search_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    memory=ConversationBufferMemory(),
    verbose=True,
)

# ✅ Market Trend Analysis Agent
trend_agent = create_agent(
    tools=[search_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    memory=ConversationBufferMemory(),
    verbose=True,
)

# ✅ Streamlit UI
st.title("📊 Multi-Agent Financial Analysis (Open-Source LLM)")

company = st.text_input("Enter a company name (e.g., Tesla, Microsoft):")

if st.button("Get Insights"):
    if company:
        st.write("🔍 Fetching latest stock market news...")
        news_response = news_agent.run(f"Find latest financial news about {company}")

        st.write("🏢 Fetching company insights...")
        company_response = company_agent.run(f"Provide key insights about {company}, like CEO, industry, and revenue.")

        st.write("📈 Analyzing stock market trends...")
        trend_response = trend_agent.run("Summarize key stock market trends affecting major companies.")

        # Display results
        st.subheader("📰 Latest Stock Market News")
        st.markdown(news_response)

        st.subheader(f"🏢 Insights on {company}")
        st.markdown(company_response)

        st.subheader("📈 Market Trend Analysis")
        st.markdown(trend_response)

    else:
        st.warning("Please enter a company name.")


