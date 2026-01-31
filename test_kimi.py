import os
import asyncio
from nicegui import ui, app
import edge_tts
import pygame
import tempfile
from dotenv import load_dotenv

load_dotenv()

VOICE_NAME = "te-IN-ShrutiNeural"

async def speak(text):
    print(f"Speaking: {text}")
    try:
        communicate = edge_tts.Communicate(text, VOICE_NAME)
        path = os.path.join(tempfile.gettempdir(), "kimi_test.mp3")
        await communicate.save(path)
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)
    except Exception as e:
        print(f"Error: {e}")

@ui.page('/')
def index():
    ui.label('KIMI TELEGU HUD TEST').classes('text-3xl font-bold')
    ui.button('TEST SOUND', on_click=lambda: speak("హలో బాస్."))

@app.on_startup
async def start():
    pygame.mixer.init()
    await speak("కిమీ సిద్ధంగా ఉంది.")

ui.run(port=8080)
