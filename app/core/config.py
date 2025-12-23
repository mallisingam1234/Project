import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"

RATE_LIMIT_REQUESTS = 5
RATE_LIMIT_WINDOW = 60

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
print("Gemini API key loaded:", GEMINI_API_KEY is not None)

