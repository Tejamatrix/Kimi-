import os
import google.generativeai as genai
import traceback
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def test_gemini():
    try:
        with open("models_log.txt", "w") as f:
            f.write("Available models:\n")
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    f.write(f"{m.name}\n")
        
        # Try different model names
        model_names = ["gemini-1.5-flash", "models/gemini-1.5-flash", "gemini-flash-latest", "gemini-2.0-flash"]
        for name in model_names:
            try:
                print(f"Testing model: {name}")
                model = genai.GenerativeModel(name)
                res = model.generate_content("Hello, who are you?")
                print(f"Success with {name}: {res.text[:50]}...")
                return
            except Exception as e:
                print(f"Failed with {name}: {e}")
        
    except Exception as e:
        print(f"Error: {e}")
        traceback.print_exc()
        traceback.print_exc()

if __name__ == "__main__":
    test_gemini()
