# Import required libraries
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from pathlib import Path


# Find the .env file
env_path = Path(__file__).parent / ".env"


# Load environment variables
load_dotenv(env_path)


# Initialize Gemini API client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# Create an empty conversation history
history = []


# Start the conversation loop
while True:

    # Get user input
    prompt = input("\nYou: ")

    # Stop the program if the user types exit
    if prompt.lower() == "exit":
        break

    # Create and store the user message
    history.append(
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=prompt)
            ]
        )
    )

    # Send the entire conversation history
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=history
    )

    # Display the generated text
    print("\nAssistant:", response.text)

    # Store the complete model message
    history.append(
        response.candidates[0].content
    )

    # Display the number of stored messages
    print("History Length:", len(history))
