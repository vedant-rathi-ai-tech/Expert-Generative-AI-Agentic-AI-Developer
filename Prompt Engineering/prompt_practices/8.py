import os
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

# Example usage
query = "Tell me about the elon musk"
response = generate_response(query)
print(response)
            