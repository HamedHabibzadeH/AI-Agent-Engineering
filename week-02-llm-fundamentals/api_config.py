import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent / ".env"

load_dotenv(env_path)

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print("API key loaded successfully.")
else:
    print("API key not found. Please check your .env file.")
