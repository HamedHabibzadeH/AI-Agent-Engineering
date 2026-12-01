import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = "I love Python programming Programming and I love AI"

encoded = encoding.encode(text)

decoded = encoding.decode(encoded)

# print("Original text:", text)
# print("Encoded text:", encoded)
# print("Number of tokens:", len(encoded))
# print("Decoded text:", decoded)
# print("Reconstruction successful:", text == decoded)


print("\nToken details:")

for token_id in encoded:
    token = encoding.decode_single_token_bytes(token_id)
    # print(token_id, "->", token)


texts = [
    "Hello world",
    "Artificial intelligence",
    "Unbelievable",
    "I am learning AI engineering.",
    "سلام دنیا",
    "salam donya",
    "من در حال یادگیری هوش مصنوعی هستم."
]

for text in texts:
    tokens = encoding.encode(text)

    print("Text:", text)
    print("Word count:", len(text.split()))
    print("Token count:", len(tokens))
    print("Token IDs:", tokens)
    print("-" * 40)
