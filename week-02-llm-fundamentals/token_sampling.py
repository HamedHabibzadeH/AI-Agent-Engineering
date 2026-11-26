import random

from stable_softmax import softmax


logits = {
    "Paris": 4.2,
    "Lyon": 1.5,
    "London": -0.8,
    "Berlin": 0.3
}

probabilities = softmax(logits)

tokens = list(probabilities.keys())
weights = list(probabilities.values())

selected_token = random.choices(
    tokens,
    weights=weights,
    k=1
)[0]

print(f"Selected token: {selected_token}")
