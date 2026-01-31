import webview
import time

def test_window():
    print("Attempting to create raw webview window...")
    try:
        window = webview.create_window('KIMI DIAGNOSTIC', 'https://google.com')
        webview.start()
        print("Window closed normally.")
    except Exception as e:
        print(f"WEBVIEW ERROR: {e}")

if __name__ == "__main__":
    test_window()
