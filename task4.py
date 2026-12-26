import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)
model = "gemma-4-26b-a4b-it"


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


# Golden set: ticket, correct category, correct priority
tickets = [
    ["I was charged twice for the same order.", "Billing", "High"],
    ["My refund of 5000 rupees has not come after one month.", "Billing", "High"],
    ["The invoice has a small spelling mistake in my company name.", "Billing", "Medium"],
    ["Can I get a copy of my last invoice?", "Billing", "Low"],
    ["What is the price of the yearly plan?", "Billing", "Low"],
    ["The app crashes every time I open it and I cannot use it.", "Technical", "High"],
    ["The website is down and our whole team cannot work.", "Technical", "High"],
    ["The search page is slow but it still works.", "Technical", "Medium"],
    ["Images sometimes do not load in the app.", "Technical", "Medium"],
    ["Which browsers does your website support?", "Technical", "Low"],
    ["Someone else logged in to my account and changed my email.", "Account", "High"],
    ["I cannot log in at all, my account is locked.", "Account", "High"],
    ["My profile shows the old phone number after I updated it.", "Account", "Medium"],
    ["How do I change my username?", "Account", "Low"],
    ["Where can I change my account language?", "Account", "Low"],
]

versions = ["v1", "v2", "v3"]
summary = []

for version in versions:
    file = open("prompts/" + version + ".txt", encoding="utf-8")
    template = file.read()
    file.close()

    correct = 0
    print()
    print("PROMPT", version)

    for row in tickets:
        ticket = row[0]
        category = row[1]
        priority = row[2]
        prompt = template.replace("{ticket}", ticket)
        answer = ask(prompt)

        if category in answer and priority in answer:
            correct = correct + 1
            mark = "Correct"
        else:
            mark = "Wrong"

        print(mark, "| Expected:", category, priority, "| Got:", answer)

    total = len(tickets)
    percent = correct / total * 100
    percent = round(percent)
    line = f"{version}: {correct}/{total} ({percent}%)"
    summary.append(line)

print()
print("ACCURACY")
for line in summary:
    print(line)