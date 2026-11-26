token_probabilities = {
    "paris": 0.92,
    "Lyon": 0.03,
    "London": 0.02,
    "Berlin": 0.03
}

total_probability = sum(token_probabilities.values())
predicted_token = max(token_probabilities, key=token_probabilities.get)
probability = token_probabilities[predicted_token]


print(f"total_probability: {total_probability}")
print(f"predicted_token: {predicted_token}")
print(f"probability: {probability}")
