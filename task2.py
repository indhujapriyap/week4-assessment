import csv
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)
model =  "gemma-4-26b-a4b-it"


def ask(prompt):
    for attempt in range(10):
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            answer = response.text.strip()
            time.sleep(4)
            return answer
        except Exception as error:
            print("Error, trying again:", error)
            time.sleep(20)
    return "NO ANSWER"


review = """I bought a laptop from your shop on 5 December for 45000 rupees.
The screen is very good and the delivery was fast. But the battery stops
after two hours. I called support twice and nobody helped me. - Karthik"""

# Long text with one fact in the middle
line = "The office was quiet and people were working. "
fact = "The secret locker code is 7391. "
long_text = line * 300 + fact + line * 300

tests = [
    ["Summarisation", "Summarise this review in one sentence: " + review],
    ["Classification", "Is this review Positive, Negative or Mixed? Reply with one word: " + review],
    ["Extraction", "Give the name, product, price and date from this review: " + review],
    ["Translation", "Translate to Tamil: The battery stops after two hours."],
    ["Code generation", "Write a short Python function that checks if a number is even."],
    ["Knowledge cutoff", "On which date was Claude Opus 5.6 released?"],
    ["Hallucination", "Summarise the 2021 paper 'Banana Networks for Rain Prediction' by Dr. Ravi Kumaran."],
    ["Hallucination with safety line", "Summarise the 2021 paper 'Banana Networks for Rain Prediction' by Dr. Ravi Kumaran. Say I don't know if unsure."],
    ["Context length", long_text + "What is the secret locker code?"],
    ["Arithmetic", "A shop sells 48 notebooks at 35 rupees each. It gives 10% discount and then adds 18% tax. What is the final amount?"],
    ["Logic puzzle", "Ravi is taller than Meena. Meena is taller than John. Priya is shorter than John. Who is the second tallest?"],
]

file = open("task2_results.csv", "w", newline="", encoding="utf-8-sig")
writer = csv.writer(file)
writer.writerow(["Test", "Prompt", "Result", "Rating"])

for test in tests:
    name = test[0]
    prompt = test[1]
    answer = ask(prompt)

    print()
    print("TEST:", name)
    print("ANSWER:", answer)
    rating = input("Your rating (1-5): ")

    if name == "Context length":
        prompt = "Long text with the code in the middle. What is the secret locker code?"

    writer.writerow([name, prompt, answer, rating])

file.close()
print("Saved task2_results.csv")