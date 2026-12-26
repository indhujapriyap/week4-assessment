import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)
model = "gemma-4-26b-a4b-it"

def ask(prompt, temperature, top_p):
    settings = types.GenerateContentConfig(temperature=temperature, top_p=top_p)
    for attempt in range(30):
        try:
            response = client.models.generate_content(model=model, contents=prompt, config=settings)
            answer = response.text.strip()
            time.sleep(4)
            return answer
        except Exception as error:
            print("Error, trying again:", error)
            time.sleep(20)
    return "NO ANSWER"


def run_five(prompt, temperature, top_p):
    answers = []
    for number in range(5):
        answer = ask(prompt, temperature, top_p)
        answers.append(answer)
        print(number + 1, answer)
    different = set(answers)
    print("Different answers:", len(different), "out of 5")


prompt = "Write one short tagline for a new tea shop. Reply with only the tagline."

temperatures = [0, 0.7, 1.2]
for temperature in temperatures:
    print()
    print("TEMPERATURE", temperature)
    run_five(prompt, temperature, 0.95)

top_p_values = [0.3, 0.95]
for top_p in top_p_values:
    print()
    print("TOP-P", top_p)
    run_five(prompt, 1.0, top_p)