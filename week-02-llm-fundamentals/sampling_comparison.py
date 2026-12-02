from temperature import temperature_softmax
from top_k_sampling import top_k_softmax
from top_p_sampling import top_p_softmax

logits = {
    "Paris": 4.2,
    "Lyon": 1.5,
    "London": -0.8,
    "Berlin": 0.3
}

temperature = 2.0

temperature_probs = temperature_softmax(
    logits, temperature
)

top_k_probs = top_k_softmax(
    logits, temperature, k=2
)

top_p_probs = top_p_softmax(
    logits, temperature, p=0.85
)

print(f"{'Token':<12}"
      f"{'Temperature':<15}"
      f"{'Top-k':<15}"
      f"{'Top-p':<15}")

print("-" * 57)

for token in logits:

    t_prob = temperature_probs.get(token, 0.0)
    k_prob = top_k_probs.get(token, 0.0)
    p_prob = top_p_probs.get(token, 0.0)

    print(
        f"{token:<12}"
        f"{t_prob:<15.4f}"
        f"{k_prob:<15.4f}"
        f"{p_prob:<15.4f}"
    )
