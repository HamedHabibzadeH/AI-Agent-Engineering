import random
from temperature import temperature_softmax


def top_k_softmax(
    logits: dict[str, float],
    temperature: float = 1.0,
    k: int = 2
) -> dict[str, float]:

    if k < 1:
        raise ValueError("k must be at least 1.")

    if not logits:
        raise ValueError("Logits cannot be empty.")

    probabilities = temperature_softmax(logits, temperature)

    sorted_tokens = sorted(
        probabilities.items(),
        key=lambda item: item[1],
        reverse=True
    )

    top_k_tokens = sorted_tokens[:k]

    total_probability = sum(
        probability for token, probability in top_k_tokens
    )

    normalized_probabilities = {}

    for token, probability in top_k_tokens:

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

    probabilities = top_k_softmax(
        logits,
        temperature=2.0,
        k=2
    )

    tokens = list(probabilities.keys())
    weights = list(probabilities.values())

    selected_token = random.choices(
        tokens,
        weights=weights,
        k=1
    )[0]

    print("Probabilities:", probabilities)
    print("Selected token:", selected_token)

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
