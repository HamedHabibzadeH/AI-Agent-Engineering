
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

from cost_calculator import calculate_cost


class LLMAssistant:

    def __init__(
        self,
        model: str = "gemini-3.5-flash-lite",
        system_instruction: str = "You are a helpful assistant."
    ):

        env_path = Path(__file__).parent / ".env"
        load_dotenv(env_path)

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key not found.")

        self.client = genai.Client(api_key=api_key)

        self.model = model
        self.system_instruction = system_instruction

        self.total_input = 0
        self.total_output = 0
        self.total_tokens = 0
        self.total_thinking = 0
        self.request_count = 0

        self.chat = self.create_chat()

    def create_chat(self):

        return self.client.chats.create(
            model=self.model,
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction
            )
        )

    def send_message(self, prompt: str) -> str:

        if not prompt.strip():
            raise ValueError("Empty prompt.")

        response = self.chat.send_message(prompt)

        self.request_count += 1

        self.update_usage(response)

        return response.text or "No text response received."

    def update_usage(
        self,
        response: types.GenerateContentResponse
    ) -> None:

        usage = response.usage_metadata

        if usage is None:
            return

        self.total_input += usage.prompt_token_count or 0

        self.total_output += usage.candidates_token_count or 0

        self.total_thinking += usage.thoughts_token_count or 0

        self.total_tokens += usage.total_token_count or 0

    def get_usage(self) -> dict:

        return {
            "request_count": self.request_count,
            "input_tokens": self.total_input,
            "output_tokens": self.total_output,
            "thinking_tokens": self.total_thinking,
            "total_tokens": self.total_tokens
        }

    def get_cost(
        self,
        input_price: float,
        output_price: float
    ) -> dict:

        return calculate_cost(
            input_tokens=self.total_input,
            output_tokens=(
                self.total_output + self.total_thinking
            ),
            input_price=input_price,
            output_price=output_price
        )

    def get_history(self) -> list:

        history = []

        for message in self.chat.get_history():

            text = " ".join(
                part.text
                for part in (message.parts or [])
                if part.text and not part.thought
            )

            history.append({
                "role": message.role,
                "content": text
            })

        return history

    def reset_conversation(self) -> None:

        self.chat = self.create_chat()


def print_help():

    print("""
Available commands:

/help       Show available commands
/history    Show conversation history
/usage      Show token usage statistics
/cost       Estimate API cost
/reset      Start a new conversation
/exit       Exit the application
""")


def main():

    assistant = LLMAssistant(
        system_instruction=(
            "You are a professional control engineering "
            "and artificial intelligence assistant. "
            "Provide accurate and concise technical answers."
        )
    )

    print("=" * 50)
    print("LLM Engineering Assistant")
    print("Model:", assistant.model)
    print("=" * 50)

    print_help()

    while True:

        prompt = input("\nYou: ").strip()

        if not prompt:
            continue

        command = prompt.lower()

        if command == "/exit":
            print("Goodbye!")
            break

        elif command == "/help":
            print_help()

        elif command == "/history":

            history = assistant.get_history()

            if not history:
                print("Conversation history is empty.")

            for message in history:
                print(
                    f"\n{message['role'].upper()}: "
                    f"{message['content']}"
                )

        elif command == "/usage":

            usage = assistant.get_usage()

            print("\nUsage Statistics:")

            for key, value in usage.items():
                print(f"{key}: {value}")

        elif command == "/cost":

            # Illustrative prices, not actual Gemini rates.
            cost = assistant.get_cost(
                input_price=0.10,
                output_price=0.40
            )

            print("\nHypothetical Cost Estimate:")

            for key, value in cost.items():
                print(f"{key}: ${value:.6f}")

        elif command == "/reset":

            assistant.reset_conversation()

            print("Conversation history cleared.")
            print("Cumulative usage statistics preserved.")

        else:

            try:

                response = assistant.send_message(prompt)

                print("\nAssistant:", response)

            except errors.APIError as e:

                print("\nAPI Error:", e)

            except ValueError as e:

                print("\nError:", e)


if __name__ == "__main__":
    main()
