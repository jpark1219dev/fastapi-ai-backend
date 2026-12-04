from openai import AsyncOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client which automatically reads OPENAI_API_KEY from .env file
client = AsyncOpenAI()

#TODO: add system prompt and user prompt
#TODO: add context windows
#TODO: check week1 day4.ipynb for more information


# messages = [
#     {"role": "system", "content": "You are a helpful assistant"},
#     {"role": "user", "content": "Hi! I'm Ed!"},
#     {"role": "assistant", "content": "Hi Ed! How can I assist you today?"},
#     {"role": "user", "content": "What's my name?"}
#     ]

async def generate_response(prompt: str) -> str:

    response = await client.responses.create(
        model="gpt-6-luna",
        input=prompt
    )

    return response.output_text