import os
import sys
import time
import psutil
import socket
import threading
import numpy as np
import pyaudio
import pygame
from datetime import datetime
from dotenv import load_dotenv
import google.generativeai as genai
import speech_recognition as sr
from elevenlabs.client import ElevenLabs
import tempfile
import asyncio
import json

from PySide6.QtCore import QUrl, QTimer, QObject, Slot, Signal, Qt
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebChannel import QWebChannel

# --- Config ---
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
client_eleven = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

WAKE_WORD_TRIGGER = "kimi"
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb" # New voice ID from user


try:
    pygame.mixer.pre_init(44100, -16, 2, 512)
    pygame.mixer.init()
except: 
    print("Mixer Init Failed")

class Bridge(QObject):
    data_updated = Signal(str)
    def __init__(self, logic):
        super().__init__()
        self.logic = logic
    @Slot()
    def trigger_mic(self): self.logic.trigger_mic()
    @Slot()
    def close_app(self): self.logic.is_running = False; QApplication.quit()

class HUD_Logic:
    def __init__(self, bridge):
        self.is_running = True
        self.bridge = bridge
        self.state = {
            "cpu": "0.00", "ram": "0.0 / 0.0 GB", "disk": "0%", "ip": "0.0.0.0",
            "time": "", "date": "", "down": "0.0", "up": "0.0",
            "msg": "KIMI Linked. Hello Boss.",
            "mic": 0
        }
        self.prev_net = psutil.net_io_counters()

    def update_state(self):
        try:
            now = datetime.now()
            self.state["time"] = now.strftime("%I:%M:%S %p")
            self.state["date"] = now.strftime("%A, %d %B %Y").upper()
            mem = psutil.virtual_memory()
            self.state["cpu"] = f"{psutil.cpu_percent():.2f}"
            self.state["ram"] = f"{mem.used / (1024**3):.1f} / {mem.total / (1024**3):.1f} GB"
            self.state["disk"] = f"{psutil.disk_usage('/').percent}%"
            curr_net = psutil.net_io_counters()
            self.state["down"] = f"{(curr_net.bytes_recv - self.prev_net.bytes_recv)*8/(1024*1024):.1f}"
            self.state["up"] = f"{(curr_net.bytes_sent - self.prev_net.bytes_sent)*8/(1024*1024):.1f}"
            self.prev_net = curr_net
            self.bridge.data_updated.emit(json.dumps(self.state))
        except: pass

    def trigger_mic(self):
        threading.Thread(target=self.interact, daemon=True).start()

    def interact(self):
        self.state["msg"] = "Listening ra puka..."
        recognizer = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            text = recognizer.recognize_google(audio, language="en-IN").lower()
            self.state["msg"] = f"Process: {text}"
            
            if "delete" in text and "file" in text:
                res = self.handle_delete(text)
            else:
                res = self.ai(text)
            
            self.state["msg"] = res
            self.speak(res)
        except:
            self.state["msg"] = "Couldn't catch that, ra puka."

    def handle_delete(self, text):
        try:
            for word in text.split():
                if "." in word:
                    path = os.path.join(os.getcwd(), word)
                    if os.path.exists(path):
                        os.remove(path)
                        return f"Success Boss. {word} delete chesesanu."
            return "Boss, ae file delete cheyyalo dorkaledu."
        except: return "Deletion error Boss."

    def ai(self, prompt):
        try:
            model = genai.GenerativeModel("gemini-flash-latest")
            res = model.generate_content(
                f"You are KIMI. Mix Telugu and English naturally. Be brief. User prompt: {prompt}"
            )
            return res.text
        except Exception as e:
            print(f"Gemini Error: {e}")
            return "Connection loss ra puka."
    def speak(self, text):
        try:
            audio = client_eleven.text_to_speech.convert(
                text=text,
                voice_id=VOICE_ID,
                model_id="eleven_multilingual_v2",
                output_format="mp3_44100_128"
            )
            f = os.path.join(tempfile.gettempdir(), f"k_{int(time.time())}.mp3")
            with open(f, "wb") as out:
                for chunk in audio:
                    out.write(chunk)
            
            pygame.mixer.music.load(f)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy(): time.sleep(0.1)
            pygame.mixer.music.unload()
            os.remove(f)
        except Exception as e:
            print(f"ElevenLabs Error: {e}")

def mic_level_loop(logic):
    try:
        p = pyaudio.PyAudio()
        stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=1024)
        while logic.is_running:
            try:
                data = np.frombuffer(stream.read(1024, exception_on_overflow=False), dtype=np.int16)
                logic.state["mic"] = min(1.0, np.abs(data).mean() / 450)
            except: pass
            time.sleep(0.04)
    except: pass

def wake_word_loop(logic):
    rec = sr.Recognizer()
    mic = sr.Microphone()
    while logic.is_running:
        try:
            with mic as source:
                rec.adjust_for_ambient_noise(source, duration=1)
                audio = rec.listen(source, phrase_time_limit=3)
            text = rec.recognize_google(audio, language="en-IN").lower()
            if WAKE_WORD_TRIGGER in text:
                logic.speak("Hi ra puka cheppu,")
                logic.trigger_mic()
        except: pass

class HUD_Window(QMainWindow):
    def __init__(self, bridge):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setFixedSize(1280, 800)
        
        self.browser = QWebEngineView()
        self.browser.setStyleSheet("background: transparent;")
        self.browser.page().setBackgroundColor(Qt.transparent)
        
        self.channel = QWebChannel()
        self.channel.registerObject("backend", bridge)
        self.browser.page().setWebChannel(self.channel)
        
        u_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "ui.html"))
        self.browser.load(QUrl.fromLocalFile(u_path))
        self.setCentralWidget(self.browser)
        self.drag_pos = None

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.drag_pos:
            self.move(event.globalPosition().toPoint() - self.drag_pos)
            event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    br = Bridge(None)
    lg = HUD_Logic(br)
    br.logic = lg
    
    # Create test file
    with open("test_file.txt", "w") as f: f.write("Delete me!")

    threading.Thread(target=mic_level_loop, args=(lg,), daemon=True).start()
    threading.Thread(target=wake_word_loop, args=(lg,), daemon=True).start()
    
    t = QTimer()
    t.timeout.connect(lg.update_state)
    t.start(100)
    
    win = HUD_Window(br)
    win.show()
    
    QTimer.singleShot(3000, lambda: lg.speak("Hello Boss. What can I do today?"))
    
    res = app.exec()
    lg.is_running = False
    sys.exit(res)
