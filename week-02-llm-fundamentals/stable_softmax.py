import math


def softmax(logits: dict[str, float]) -> dict[str, float]:

    max_logit = max(logits.values())

    exp_logits = {}

    for token, logit in logits.items():
        exp_logits[token] = math.exp(logit - max_logit)

    total_exp = sum(exp_logits.values())

    probabilities = {}

    for token, exp_value in exp_logits.items():
        probabilities[token] = exp_value / total_exp

    return probabilities


if __name__ == "__main__":
    logits = {
        "Paris": 1004.2,
        "Lyon": 1001.5,
        "London": 999.2,
        "Berlin": 1000.3
    }
    probabilities = softmax(logits)
    for token, probability in probabilities.items():
        print(f"{token}: {probability:.3f}")

    print(f"Total probability: {sum(probabilities.values()):.3f}")
