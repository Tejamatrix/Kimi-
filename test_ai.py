import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(dotenv_path='app/.env')
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

def test_kimi():
    print(f"Testing with API Key: {OPENROUTER_API_KEY[:10]}...")
    try:
        response = client.chat.completions.create(
            model="mistralai/mistral-7b-instruct:free",
            messages=[
                {"role": "system", "content": "You are KIMI. Always include 'STEPS:' in your response if there are actions."},
                {"role": "user", "content": "I want to install VS Code. Give me steps."}
            ]
        )
        content = response.choices[0].message.content
        print("\n--- Response ---")
        print(content)
        print("\n--- End Response ---")
        
        if "STEPS:" in content:
            print("\nSUCCESS: 'STEPS:' keyword found!")
        else:
            print("\nWARNING: 'STEPS:' keyword NOT found. AI might need stronger prompting.")
            
    except Exception as e:
        print(f"\nERROR: {str(e)}")

if __name__ == "__main__":
    test_kimi()
