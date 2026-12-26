import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)
model = "gemini-3.5-flash-lite" 



def ask(prompt):
    settings = types.GenerateContentConfig(temperature=0)
    for attempt in range(10):
        try:
            response = client.models.generate_content(model=model, contents=prompt, config=settings)
            answer = response.text.strip()
            time.sleep(4)
            return answer
        except Exception as error:
            print("Error, trying again:", error)
            time.sleep(20)
    return "NO ANSWER"


# Take only the number after the word Answer
def get_number(reply):
    parts = reply.split("Answer:")
    number = parts[-1]
    number = number.replace("*", "")
    number = number.replace(",", "")
    number = number.strip()
    number = number.strip(".")
    return number


# Word problem and correct answer
problems = [
    ["A shop has 120 pens. It sells 45 and then buys 30 more. How many pens are there?", "105"],
    ["A bus has 38 people. At the first stop 12 get down and 7 get in. At the second stop 9 get down and 15 get in. How many people are in the bus?", "39"],
    ["Ravi buys 6 books at 85 rupees each and 4 pens at 15 rupees each. He pays 1000 rupees. How many rupees does he get back?", "430"],
    ["A team closes 24 tickets per day for 5 days. Then it closes 18 per day for 3 days. How many tickets were closed in total?", "174"],
    ["A tank has 500 litres. Every hour 35 litres come in and 60 litres go out. How many litres are left after 8 hours?", "300"],
]

ending = " End your reply with this line: Answer: number (only the number, no unit)"

plain_correct = 0
steps_correct = 0

for row in problems:
    question = row[0]
    correct = row[1]

    plain_reply = ask(question + " Do not explain." + ending)
    plain_number = get_number(plain_reply)
    if plain_number == correct:
        plain_correct = plain_correct + 1

    steps_reply = ask(question + " Think step by step." + ending)
    steps_number = get_number(steps_reply)
    if steps_number == correct:
        steps_correct = steps_correct + 1

    print()
    print("Question:", question)
    print("Correct:", correct, "| Plain:", plain_number, "| Step by step:", steps_number)

print()
print(f"Plain: {plain_correct}/5 correct")
print(f"Think step by step: {steps_correct}/5 correct")