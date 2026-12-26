# Week 4 Assessment

## How to run
1. Create a venv and install the packages.
2. Put GEMINI_API_KEY in a .env file.
3. Run each file, for example: py task1.py

Models used:
- Gemma 4 for task2.py, task4.py and task4_steps.py
- Gemini 3.5 Flash-Lite for task4_extract.py and task4_sampling.py
- The Gemma server was busy many times (503 error).

## Task 1: Model recommendation
1. For the public support bot I choose Gemini 3.8 Flash.
2. It has the lowest monthly cost in my table (157.5 dollars).
3. For the private on-premise tool I choose Llama 4.
4. Its weights are open, so it can run on the company's own server.
5. The private data does not go outside the company.

Sources:
- https://developers.openai.com/api/docs/models/gpt-6.2-sol
- https://platform.claude.com/docs/en/models/opus-5-6/overview
- https://www.llama.com/
- https://aistudio.google.com/docs/pricing

## Task 2: Limitations
The results table is in task2_results.csv.
The model did not make up a summary for the fake paper.
With "say I don't know if unsure", the answer was shorter and clearer.

Five safeguards:
1. Tell the model to say "I don't know" if it is not sure.
2. Give the model company documents to answer from.
3. Use normal code for calculations, not the LLM.
4. A person must check important answers like refunds.
5. Do not send passwords or private data to the model.

## Task 3: Encoder and decoder
1. An encoder-only model like BERT reads the full sentence from both sides.
2. It is good for classification and finding missing words.
3. A decoder-only model like GPT-2 sees only the words before.
4. It writes the next word one by one, so it is good for generating text.
5. RNNs read words one by one, so they are slow and forget old words.
6. Transformers look at all words together, so they train faster and handle long text better.

## Task 4: Results
Classification:
v1: 14/15 (93%)
v2: 14/15 (93%)
v3: 14/15 (93%)
The tickets were short and clear, so the basic prompt also worked well.

Word problems:
Plain: 4 out of 4 replies were correct
Think step by step: 3 out of 3 replies were correct
The other 3 prompts got no reply because the server was busy.

Different answers out of 5:
Temperature 0: 3
Temperature 0.7: 3
Temperature 1.2: 2
Top-p 0.3: 2
Top-p 0.95: 4
This Gemini model ignores temperature and top-p, so these numbers
do not show the real effect. Normally a low temperature gives
almost the same answer and a high temperature gives more variety.

Resume extraction:
Plain: 5/5 invalid JSON
JSON mode: 1/5 invalid JSON
Without JSON mode, the model added extra marks around the JSON.
In JSON mode, one answer came inside a list, so it was invalid.
Better prompts gave shorter and more exact answers.