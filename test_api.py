import os
from openai import OpenAI
from dotenv import load_dotenv
import traceback

load_dotenv()
key = os.getenv("OPENROUTER_API_KEY")
print(f"Testing Key: {key[:10]}...{key[-5:]}")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=key,
)

try:
    print("Sending request to OpenRouter...")
    response = client.chat.completions.create(
        model="google/gemma-3-4b-it:free",
        messages=[{"role": "user", "content": "Hello"}],
    )
    print("Success!")
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print("FAILED!")
    traceback.print_exc()
