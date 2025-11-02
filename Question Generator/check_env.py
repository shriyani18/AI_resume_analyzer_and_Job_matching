from dotenv import load_dotenv
import os

load_dotenv()
print("Gemini key from .env:", os.getenv("GEMINI_API_KEY"))
