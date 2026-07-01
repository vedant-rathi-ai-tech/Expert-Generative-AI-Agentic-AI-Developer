from agno.models.groq import Groq
from agno.agent import Agent
from agno.tools.openweather import OpenWeatherTools
from dotenv import load_dotenv
load_dotenv()

weather_agent = Agent(
    name = 'Weather Agent',
    model = Groq(id = 'llama-3.3-70b-versatile'),
    tools = [OpenWeatherTools()],
    instructions =[
        'Fetch the current weather for a given location',
        'Provide the current temperature, humidity, and weather conditions',
        'Provide a 3-day weather forecast for the location'
    ],
    markdown = True,
    debug_mode = True
)

weather_agent.print_response(
    'Fetch the current weather for Mumbai City and provide a 3-day forecast.',
    stream = True
)