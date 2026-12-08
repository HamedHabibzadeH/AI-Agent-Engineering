from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path


env_path = Path(__file__).parent / ".env"

load_dotenv(env_path)

client = OpenAI()

print("OpenAI client initialized successfully.")
print(type(client))
