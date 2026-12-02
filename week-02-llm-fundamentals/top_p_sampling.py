import random
from temperature import temperature_softmax


def top_p_softmax(
    logits: dict[str, float],
    temperature: float = 1.0,
    p: float = 0.9
) -> dict[str, float]:

    # Input validation
    if not 0 < p <= 1:
        raise ValueError("p must be between 0 and 1.")

    if not logits:
        raise ValueError("Logits cannot be empty.")

    # Calculate probabilities
    probabilities = temperature_softmax(
        logits,
        temperature
    )

    # Sort tokens by probability
    sorted_tokens = sorted(
        probabilities.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # Select tokens using cumulative probability
    cumulative_probability = 0.0
    top_p_tokens = []

    for token, probability in sorted_tokens:

        top_p_tokens.append((token, probability))

        cumulative_probability += probability

        if cumulative_probability >= p:
            break

    # Renormalize probabilities
    total_probability = sum(
        probability for token, probability in top_p_tokens
    )

    normalized_probabilities = {}

    for token, probability in top_p_tokens:

        normalized_probabilities[token] = (
            probability / total_probability
        )

    return normalized_probabilities


if __name__ == "__main__":

    logits = {
        "Paris": 4.2,
        "Lyon": 1.5,
        "London": -0.8,
        "Berlin": 0.3
    }

    temperature = 2.0
    p = 0.85

    probabilities = top_p_softmax(
        logits,
        temperature,
        p
    )

    print("Temperature:", temperature)
    print("Top-p:", p)
    print("Probabilities:", probabilities)
    print("Total probability:", sum(probabilities.values()))

    # Random sampling
    tokens = list(probabilities.keys())
    weights = list(probabilities.values())

    selected_token = random.choices(
        tokens,
        weights=weights,
        k=1
    )[0]

    print("Selected token:", selected_token)

    # Statistical evaluation
    num_samples = 10000

    counts = dict.fromkeys(tokens, 0)

    for _ in range(num_samples):

        selected_token = random.choices(
            tokens,
            weights=weights,
            k=1
        )[0]

        counts[selected_token] += 1

    print("\nStatistical Evaluation:")

    for token, count in counts.items():

        theoretical = probabilities[token]
        empirical = count / num_samples
        error = abs(theoretical - empirical)

        print(
            f"{token}: "
            f"Theoretical={theoretical:.4f}, "
            f"Empirical={empirical:.4f}, "
            f"Error={error:.4f}"
        )
