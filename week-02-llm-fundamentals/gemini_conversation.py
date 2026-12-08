import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"

load_dotenv(env_path)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

history = []

while True:

    prompt = input("\nYou: ")

    if prompt.lower() == "exit":
        break

    history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=prompt)]
        )
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=history
    )

    print("\nAssistant:")
    print(response.text)

    history.append(
        response.candidates[0].content
    )

    print("\nHistory Length:", len(history))
H