import speech_recognition as sr
try:
    print("Listing microphones...")
    mics = sr.Microphone.list_microphone_names()
    print(f"Mics found: {mics}")
    mic = sr.Microphone()
    print("Microphone instance created!")
except Exception as e:
    print(f"SpeechRecognition failed: {e}")
