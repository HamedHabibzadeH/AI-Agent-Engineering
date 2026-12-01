import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

context_window = 4096
reserved_output = 1000

system_prompt = "It is a helpful AI assistant."

user_prompt = "Explain reinforcement learning."

system_tokens = len(encoding.encode(system_prompt))
user_tokens = len(encoding.encode(user_prompt))

conversation_history = [
    "User: What is artificial intelligence?",
    "Assistant: AI is the simulation of human intelligence.",
    "User: What is machine learning?",
    "Assistant: Machine learning is a subset of AI."
]
conversation_history = conversation_history * 100

history_tokens = 0

for message in conversation_history:
    history_tokens += len(encoding.encode(message))


total_input = system_tokens + user_tokens + history_tokens

remaining = context_window - total_input - reserved_output

while remaining < 0 and conversation_history:
    removed_massage = conversation_history.pop(0)
    removed_tokens = len(encoding.encode(removed_massage))
    history_tokens -= removed_tokens
    total_input = system_tokens + user_tokens + history_tokens
    remaining = context_window - total_input - reserved_output


print("Context window:", context_window)
print("System tokens:", system_tokens)
print("User tokens:", user_tokens)
print("History tokens:", history_tokens)
print("Total input tokens:", total_input)
print("Reserved output:", reserved_output)
print("Remaining tokens:", remaining)

if remaining >= 0:
    print("Context budget is valid.")
else:
    print("Context window exceeded!")
