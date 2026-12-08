from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"

load_dotenv(env_path)

client = OpenAI()

prompt = input("Enter your prompt: ")

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt,
    max_output_tokens=300
)

print("\nAssistant:")
print(response.output_text)
