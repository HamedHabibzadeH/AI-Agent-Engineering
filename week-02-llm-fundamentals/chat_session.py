import os
from google import genai
from google.genai import errors
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"

load_dotenv(env_path)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

while True:

    prompt = input("\nYou: ").strip()

    if prompt.lower() == "exit":
        break

    if prompt.lower() == "history":

        for index, message in enumerate(chat.get_history()):

            print(f"\nMessage {index + 1}")
            print("Role:", message.role)

            for part in message.parts or []:
                if part.text is not None:
                    print("Text:", part.text)

        continue

    if not prompt:
        continue

    try:
        response = chat.send_message(prompt)

    except errors.APIError as e:
        print("\nAPI Error:", e)
        continue

    print("\nAssistant:", response.text)

    print("History Length:", len(chat.get_history()))
