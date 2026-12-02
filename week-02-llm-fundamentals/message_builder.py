class ConversationManager:

    def __init__(self, system_prompt: str):

        self.system_prompt = system_prompt

        self.messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

    def add_user_message(self, content: str) -> None:

        self.messages.append({
            "role": "user",
            "content": content
        })

    def add_assistant_message(self, content: str) -> None:

        self.messages.append({
            "role": "assistant",
            "content": content
        })

    def get_messages(self) -> list[dict[str, str]]:

        return [message.copy() for message in self.messages]

    def clear_history(self) -> None:

        self.messages = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]


if __name__ == "__main__":

    conversation = ConversationManager(
        system_prompt="You are an industrial monitoring assistant."
    )

    conversation.add_user_message(
        "Motor temperature is 110 C."
    )

    conversation.add_assistant_message(
        "What is the maximum safe temperature?"
    )

    conversation.add_user_message(
        "Maximum safe temperature is 85 C."
    )

    for message in conversation.get_messages():

        print(
            f"{message['role'].upper()}: "
            f"{message['content']}"
        )

    conversation.clear_history()

    print("\nAfter clearing history:")

    print(conversation.get_messages())
