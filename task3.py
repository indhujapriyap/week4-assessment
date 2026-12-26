import numpy as np
import matplotlib.pyplot as plt
from transformers import pipeline

np.random.seed(42)


def softmax(scores):
    biggest = np.max(scores, axis=1, keepdims=True)
    scores = scores - biggest
    powers = np.exp(scores)
    total = np.sum(powers, axis=1, keepdims=True)
    result = powers / total
    return result


def attention(x, size):
    # Random weights, because this model is not trained
    WQ = np.random.randn(8, size)
    WK = np.random.randn(8, size)
    WV = np.random.randn(8, size)
    Q = x @ WQ
    K = x @ WK
    V = x @ WV
    scores = Q @ K.T
    scores = scores / np.sqrt(size)
    weights = softmax(scores)
    output = weights @ V
    return weights, output


# 4 words, each word has 8 numbers
words = ["The", "cat", "is", "sleeping"]
x = np.random.randn(4, 8)

print("SINGLE HEAD ATTENTION")
weights, output = attention(x, 8)
print("Words:", words)
print(np.round(weights, 2))
row_sums = np.sum(weights, axis=1)
print("Sum of each row:", np.round(row_sums, 2))
print("Output shape:", output.shape)

print()
print("TWO HEADS")
weights1, head1 = attention(x, 4)
weights2, head2 = attention(x, 4)
joined = np.concatenate([head1, head2], axis=1)
WO = np.random.randn(8, 8)
final = joined @ WO
print("Head 1 shape:", head1.shape)
print("Head 2 shape:", head2.shape)
print("Joined shape:", joined.shape)
print("Final shape:", final.shape)

print()
print("POSITIONAL ENCODING")
positions = 10
dimensions = 8
table = np.zeros((positions, dimensions))
for pos in range(positions):
    for i in range(0, dimensions, 2):
        angle = pos / 10000 ** (i / dimensions)
        table[pos][i] = np.sin(angle)
        table[pos][i + 1] = np.cos(angle)
print(np.round(table, 2))

plt.imshow(table)
plt.colorbar()
plt.title("Positional Encoding")
plt.xlabel("Dimension")
plt.ylabel("Position")
plt.savefig("positional_encoding.png")
plt.show()

print()
print("BERT FILL MASK")
bert = pipeline("fill-mask", model="bert-base-uncased")
results = bert("The customer wants a [MASK] for the broken phone.")
for result in results:
    score = round(result["score"], 3)
    print(result["token_str"], score)

print()
print("GPT-2 TEXT GENERATION")
gpt2 = pipeline("text-generation", model="gpt2")
results = gpt2("The customer called support because", max_new_tokens=20)
print(results[0]["generated_text"])