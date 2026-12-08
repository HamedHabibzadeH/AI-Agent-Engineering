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

total_inputs = 0
total_outputs = 0
total_tokens = 0
request_count = 0

while True:

    prompt = input("\nYou: ").strip()

    if prompt.lower() == "exit":
        break
    if not prompt:
        continue

    try:
        response = chat.send_message(prompt)
    except errors.APIError as e:
        print("\nAPI Error:", e)
        continue

    print("\nAssistant:", response.text)

    request_count += 1

    usage = response.usage_metadata

    if usage is not None:

        input_tokens = usage.prompt_token_count or 0
        output_tokens = usage.candidates_token_count or 0
        tokens = usage.total_token_count or 0

        total_inputs += input_tokens
        total_outputs += output_tokens
        total_tokens += tokens

        print("/nCurrent Request:")
        print(f"  Input Tokens: {input_tokens}")
        print(f"  Output Tokens: {output_tokens}")
        print(f"  Total Tokens: {tokens}")

    print("/nSession Statistics:")
    print("Successful Requests:", request_count)
    print("Total Input Tokens:", total_inputs)
    print("Total Output Tokens:", total_outputs)
    print("Total Tokens:", total_tokens)
    print("History Length:", len(chat.get_history()))
