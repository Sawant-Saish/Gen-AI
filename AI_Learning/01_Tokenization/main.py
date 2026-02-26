import tiktoken

encoder = tiktoken.encoding_for_model("gpt-4o")

data = "This is the data or the text that needs to be tokenized"

tokens = encoder.encode(data)

print(tokens) 


text_after_decoding = encoder.decode([2500, 382, 290, 1238, 503, 290, 2201, 484, 4414, 316, 413, 6602, 2110])

print(text_after_decoding)
