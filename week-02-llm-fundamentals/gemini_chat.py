import os
from google import genai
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

    prompt = input("\nYou: ")

    if prompt.lower() == "exit":
        break

    if prompt.lower() == "history":

        for message in chat.get_history():

            print("\nRole:", message.role)

            for part in message.parts or []:
                if part.text:
                    print("Content:", part.text)

        continue

    response = chat.send_message(prompt)

    print("\nAssistant:")
    print(response.text)

    print("\nHistory Length:", len(chat.get_history()))
