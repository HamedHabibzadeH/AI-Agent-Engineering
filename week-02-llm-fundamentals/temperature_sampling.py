import random
from temperature import temperature_softmax

logits = {
    "Paris": 4.2,
    "Lyon": 1.5,
    "London": -0.8,
    "Berlin": 0.3
}

temperature = 2.0

probabilities = temperature_softmax(logits, temperature)

tokens = list(probabilities.keys())
weights = list(probabilities.values())

selected_token = random.choices(
    tokens,
    weights=weights,
    k=1
)[0]

print("Temperature:", temperature)
print("Probabilities:", probabilities)
print("Selected token:", selected_token)


# Statistical sampling to evaluate the probabilities

num_samples = 10000

counts = dict.fromkeys(tokens, 0)

for _ in range(num_samples):

    selected_token = random.choices(
        tokens,
        weights=weights,
        k=1
    )[0]

    counts[selected_token] += 1

print("\nSampling results:")

for token, count in counts.items():

    empirical_probability = count / num_samples

    print(
        f"{token}: "
        f"{empirical_probability:.4f}"
    )
