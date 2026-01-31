import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ELEVENLABS_API_KEY")

def list_voices():
    url = "https://api.elevenlabs.io/v1/voices"
    headers = {
        "Accept": "application/json",
        "xi-api-key": api_key
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        voices = response.json()["voices"]
        print(f"Found {len(voices)} voices:")
        for v in voices:
            print(f"{v['name']} - {v['category']} - {v['voice_id']}")
    else:
        print(f"Error {response.status_code}: {response.text}")

if __name__ == "__main__":
    list_voices()
