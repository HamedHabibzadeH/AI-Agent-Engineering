import math

logits = {
    "paris": 4.2,
    "Lyon": 1.5,
    "London": -0.8,
    "Berlin": 0.3
}

exp_logits = {}
for token, logit in logits.items():
    exp_logits[token] = math.exp(logit)

print(exp_logits)

total_exp = sum(exp_logits.values())

probabilities = {}
for token, exp_value in exp_logits.items():
    probabilities[token] = exp_value / total_exp

print(probabilities)
