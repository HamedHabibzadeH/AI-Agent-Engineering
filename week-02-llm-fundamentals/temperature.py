from stable_softmax import softmax


def temperature_softmax(
    logits: dict[str, float],
    temperature: float = 1.0
) -> dict[str, float]:

    if temperature < 0:
        raise ValueError("Temperature cannot be negative.")

    if temperature == 0:
        best_token = max(logits, key=logits.get)

        return {
            token: 1.0 if token == best_token else 0.0
            for token in logits
        }

    scaled_logits = {
        token: logit / temperature
        for token, logit in logits.items()
    }

    return softmax(scaled_logits)


if __name__ == "__main__":

    logits = {
        "Paris": 4.2,
        "Lyon": 1.5,
        "London": -0.8,
        "Berlin": 0.3
    }

    temperatures = [0, 0.1, 0.5, 1, 2, 5]

    for t in temperatures:
        probabilities = temperature_softmax(logits, t)

        print(f"Temperature: {t}")
        print(probabilities)
        print("-" * 40)
