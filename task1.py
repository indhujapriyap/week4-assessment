import tiktoken

# Comparison table (typed by hand from the official websites)
models = [
    ["GPT", "OpenAI", "Closed", "1.05M", "General work, coding"],
    ["Claude", "Anthropic", "Closed", "1M", "Coding, long documents"],
    ["Llama 4", "Meta", "Open", "1M to 10M", "Runs on own server"],
    ["Gemini", "Google", "Closed", "1M", "Text, image, audio, video"],
]

print("MODEL COMPARISON")
print("Family | Owner | Weights | Context | Strengths")
for row in models:
    print(row[0], "|", row[1], "|", row[2], "|", row[3], "|", row[4])

# Five texts
sentence = "The customer wants a refund for the last order."

paragraph = """Our company sells phones and laptops online. Many customers
contact us every day with questions about orders, payments and delivery.
The support team reads each message and sends a reply. This takes a lot of
time, so we want to use a chatbot for the simple questions."""

page = paragraph * 8

json_text = '{"name": "Priya", "city": "Chennai", "skills": ["Python", "SQL"], "years": 2}'

tamil = "நான் இன்று சென்னைக்கு செல்கிறேன்"

texts = {
    "Sentence": sentence,
    "Paragraph": paragraph,
    "Page": page,
    "JSON": json_text,
    "Tamil": tamil,
}

# Count the tokens
encoder = tiktoken.get_encoding("o200k_base")

print()
print("TOKEN TABLE")
print("Text | Words | Tokens | Words per token | Fits 8k | Fits 128k")
for name in texts:
    text = texts[name]
    word_list = text.split()
    words = len(word_list)
    token_list = encoder.encode(text)
    tokens = len(token_list)
    ratio = words / tokens
    ratio = round(ratio, 2)

    if tokens <= 8000:
        fits_8k = "Yes"
    else:
        fits_8k = "No"

    if tokens <= 128000:
        fits_128k = "Yes"
    else:
        fits_128k = "No"

    print(name, "|", words, "|", tokens, "|", ratio, "|", fits_8k, "|", fits_128k)


# Prices are for 1 million tokens
def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    input_cost = input_tokens / 1000000 * price_in
    output_cost = output_tokens / 1000000 * price_out
    total = input_cost + output_cost
    return total


chats = 1000 * 30
input_tokens = chats * 1500
output_tokens = chats * 400

# Model name, input price, output price in dollars
prices = [
    ["GPT-6.2 Sol", 2.00, 10.00],
    ["Claude Sonnet 5.6", 2.00, 10.00],
    ["Gemini 3.8 Flash", 1.50, 7.50],
]

print()
print("MONTHLY COST (30 days)")
print("Input tokens:", input_tokens)
print("Output tokens:", output_tokens)
for row in prices:
    cost = estimate_cost(input_tokens, output_tokens, row[1], row[2])
    cost = round(cost, 2)
    print(row[0], ": $", cost)