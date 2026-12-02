from openai import AsyncOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = AsyncOpenAI()


async def generate_response(prompt: str) -> str:

    response = await client.responses.create(
        model="gpt-6-luna",
        input=prompt
    )

    return response.output_text