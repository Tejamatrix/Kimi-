import os
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ELEVENLABS_API_KEY")
client = ElevenLabs(api_key=api_key)

def list_voices():
    try:
        print(f"Using API Key: {api_key[:5]}...{api_key[-5:]}")
        voices = client.voices.get_all()
        print(f"Total voices found: {len(voices.voices)}")
        for v in voices.voices:
            print(f" - {v.name} (Category: {v.category}): {v.voice_id}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    list_voices()
