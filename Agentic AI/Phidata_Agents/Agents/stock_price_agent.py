from phi.tools.yfinance import YFinanceTools
from phi.model.groq import Groq
from phi.agent import Agent
from dotenv import load_dotenv
load_dotenv()

stock_price_agent = Agent(
    name = 'Stock Price Agent',
    model = Groq(id = 'llama-3.3-70b-versatile'),
    tools = [YFinanceTools()],
    instructions = [
        'Fetch the latest stock price for a given company',
        'Provide the current stock price along with any relevant market data',
        'Provide insights and predictions for next trading day'
    ],
    show_tool_calls = True,
    markdown = True,
    debug_mode = True
)

stock_price_agent.print_response(
    'Fetch the latest stock price for BNY Mellon (BK) and provide insights for the next trading day.',
    stream = True
)