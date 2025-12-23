from groq import Groq
from backend.config import GROQ_API_KEY, MODEL_NAME
import json
import re
from .quiz_generator import generate_quiz  # relative import

client = Groq(api_key=GROQ_API_KEY)

def generate_ai_quiz(text, max_retries=3):
    text_snippet = text[:3000]

    prompt = f"""
You are a quiz generator AI.

Instructions:
- Generate 5 multiple-choice questions from the text below.
- Each question must have 4 options labeled a), b), c), d)
- Provide only JSON output like:

[
  {{
    "question": "What is ChatGPT?",
    "options": ["ML model", "LLM", "Chatbot", "Robot"],
    "answer": "LLM"
  }}
]

- Do not include any explanations or text outside the JSON.

Text:
{text_snippet}
"""

    for attempt in range(max_retries):
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content.strip()

        match = re.search(r'(\[.*\])', content, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError:
                continue

    # Fallback if AI fails
    print("AI failed to generate valid JSON. Using fallback generator.")
    return [q.dict() for q in generate_quiz(text)]
