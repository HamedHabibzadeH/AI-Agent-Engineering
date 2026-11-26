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

num_samples = 1000000

counts = dict.fromkeys(tokens, 0)

for _ in range(num_samples):

    selected_token = random.choices(
        tokens,
        weights=weights,
        k=1
    )[0]

    counts[selected_token] += 1

print(counts)

empirical_probabilities = {
    token: count / num_samples
    for token, count in counts.items()
}

print(f"{'Token':<12}{'Theoretical':<15}{'Empirical':<15}{'Error':<10}")

for token in tokens:

    theoretical = probabilities[token]
    empirical = empirical_probabilities[token]

    error = abs(theoretical - empirical)

    print(f"{token:<12}{theoretical:<15.4f}{empirical:<15.4f}{error:<10.4f}")
