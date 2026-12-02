import tiktoken

enc = tiktoken.encoding_for_model('gpt-4o')

text = 'Hey there, I am Manan Dudhwala'
tokens = enc.encode(text)
print("Tokens", tokens)

decoded = enc.decode([25216, 1354, 11, 357, 939, 3265, 270, 137020, 40658, 2528])

print("Decoded", decoded)