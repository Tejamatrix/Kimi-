import os
import time
import tempfile
import pygame
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()
client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

def test_speak():
    try:
        from elevenlabs.client import ElevenLabs
        c = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
        print("Listing available voices:")
        voices = c.voices.get_all()
        for v in voices.voices:
            print(f"Name: {v.name}, ID: {v.voice_id}")
        
        if voices.voices:
            v_id = voices.voices[0].voice_id
            print(f"Testing with first available voice: {voices.voices[0].name} ({v_id})")
    except Exception as e:
        print(f"Error: {e}")
        f = os.path.join(tempfile.gettempdir(), "test_11.mp3")
        with open(f, "wb") as out:
            for chunk in audio_gen:
                out.write(chunk)
        
        pygame.mixer.init()
        print("Playing audio...")
        pygame.mixer.music.load(f)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        pygame.mixer.music.unload()
        os.remove(f)
        print("Success!")
    except Exception as e:
        print(f"Error: {e}")
        
        print("Playing audio...")
        pygame.mixer.music.load(f)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        pygame.mixer.music.unload()
        os.remove(f)
        print("Success!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_speak()
