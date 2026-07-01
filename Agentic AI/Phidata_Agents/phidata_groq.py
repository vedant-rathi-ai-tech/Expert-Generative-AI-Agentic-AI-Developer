from phi.agent import Agent
from phi.model.groq import Groq
from dotenv import load_dotenv

load_dotenv()

sample_agent = Agent(
    model = Groq(id = 'llama-3.3-70b-versatile'),
    markdown = True
)

sample_agent.print_response('about LIC stock??')