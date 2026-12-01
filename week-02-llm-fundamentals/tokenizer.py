text = "I love Python and I love AI"

tokens = text.split()

vocabulary = {}

for token in tokens:
    if token not in vocabulary:
        vocabulary[token] = len(vocabulary)

print("Tokens:", tokens)
print("Vocabulary:", vocabulary)
print("Vocabulary size:", len(vocabulary))


encoded = []

for token in tokens:
    encoded.append(vocabulary[token])

print("Encoded text:", encoded)


inverse_vocabulary = {
    token_id: token
    for token, token_id in vocabulary.items()
}

decoded_tokens = []

for token_id in encoded:
    decoded_tokens.append(inverse_vocabulary[token_id])

decoded_text = " ".join(decoded_tokens)

print("Decoded tokens:", decoded_tokens)
print("Decoded text:", decoded_text)

print("Reconstruction successful:", text == decoded_text)
