import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, ValidationError

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=key)
model = "gemini-3.5-flash-lite"  


class Resume(BaseModel):
    name: str
    skills: list[str]
    years_experience: int


def ask(prompt, json_mode):
    if json_mode:
        settings = types.GenerateContentConfig(temperature=0, response_mime_type="application/json")
    else:
        settings = types.GenerateContentConfig(temperature=0)

    for attempt in range(3):
        try:
            response = client.models.generate_content(model=model, contents=prompt, config=settings)
            answer = response.text.strip()
            time.sleep(4)
            return answer
        except Exception as error:
            print("Error, trying again:", error)
            time.sleep(20)
    return "NO ANSWER"


# Resume paragraph and the expected JSON
resumes = [
    ["Priya Sharma is a data analyst with 3 years of experience. She works with SQL, Excel and Power BI.",
     {"name": "Priya Sharma", "skills": ["SQL", "Excel", "Power BI"], "years_experience": 3}],
    ["Arun Kumar has worked as a Python developer for 5 years. His skills are Python, Django and Docker.",
     {"name": "Arun Kumar", "skills": ["Python", "Django", "Docker"], "years_experience": 5}],
    ["Meena Raj is a fresher with 0 years of experience. She knows Java and HTML.",
     {"name": "Meena Raj", "skills": ["Java", "HTML"], "years_experience": 0}],
    ["With 8 years in testing, John Peter is good at Selenium, Jira and Postman.",
     {"name": "John Peter", "skills": ["Selenium", "Jira", "Postman"], "years_experience": 8}],
    ["Fatima Ali started as a web designer two years ago. She uses Figma, CSS and JavaScript.",
     {"name": "Fatima Ali", "skills": ["Figma", "CSS", "JavaScript"], "years_experience": 2}],
]

instruction = "Extract name, skills (list) and years_experience (whole number) from this resume as JSON: "


def test_resumes(json_mode):
    invalid = 0
    matched = 0
    for row in resumes:
        text = row[0]
        expected = row[1]
        answer = ask(instruction + text, json_mode)
        print(answer)
        try:
            resume = Resume.model_validate_json(answer)
            print("Valid")
            if resume.model_dump() == expected:
                matched = matched + 1
        except ValidationError:
            print("Invalid")
            invalid = invalid + 1
    return invalid, matched


print("WITHOUT JSON MODE")
plain_invalid, plain_matched = test_resumes(False)

print()
print("WITH JSON MODE")
json_invalid, json_matched = test_resumes(True)

print()
print(f"Plain: {plain_invalid}/5 invalid JSON, {plain_matched}/5 same as expected")
print(f"JSON mode: {json_invalid}/5 invalid JSON, {json_matched}/5 same as expected")

# Bad prompt and better prompt
prompts = [
    ["Write about Python.",
     "Write 3 short points on why beginners should learn Python. Use simple words."],
    ["Write a mail.",
     "Write a polite 4 line email to a customer named Ravi. Say his refund will come in 5 working days."],
    ["Fix this: she go to office yesterday",
     "Correct the grammar of this sentence. Reply with only the corrected sentence: she go to office yesterday"],
]

for row in prompts:
    print()
    print("BAD PROMPT:", row[0])
    print(ask(row[0], False))
    print()
    print("BETTER PROMPT:", row[1])
    print(ask(row[1], False))