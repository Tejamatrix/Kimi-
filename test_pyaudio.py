import pyaudio
try:
    p = pyaudio.PyAudio()
    print("PyAudio initialized successfully!")
    print(f"Default input device: {p.get_default_input_device_info()}")
    p.terminate()
except Exception as e:
    print(f"PyAudio failed: {e}")
