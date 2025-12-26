from groq import Groq
from backend.config import GROQ_API_KEY, MODEL_NAME
from models.quiz_schema import QuizQuestionSchema
import json
import re

client = Groq(api_key=GROQ_API_KEY)

def generate_ai_quiz(text, mode="mcq", num_questions=5):
    """
    Generates AI-powered MCQs or QA from document text.
    Returns list of QuizQuestionSchema objects.
    """
    text_snippet = text[:3000]  # Limit for API input

    if mode == "mcq":
        prompt = f"""
You are an expert quiz generator. Generate {num_questions} multiple-choice questions 
from the following text. 

Rules:
1. Each question must be clear, standalone, and answerable from the text.
2. Each MCQ must have exactly 4 options (a,b,c,d) with only one correct answer.
3. Return ONLY JSON in this format:

[
  {{
    "type": "mcq",
    "question": "Which is the largest planet?",
    "options": ["Earth", "Mars", "Jupiter", "Venus"],
    "answer": "Jupiter"
  }}
]

Text:
{text_snippet}
"""
    else:
        prompt = f"""
You are an expert quiz generator. Generate {num_questions} short-answer questions 
from the following text. 

Rules:
1. Each question must have a clear answer in 1-2 sentences.
2. Return ONLY JSON in this format:

[
  {{
    "type": "qa",
    "question": "What is the Sun?",
    "answer": "The Sun is the star at the center of our solar system."
  }}
]

Text:
{text_snippet}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    content = response.choices[0].message.content.strip()

    # Extract JSON from AI response
    match = re.search(r'(\[.*\])', content, re.DOTALL)
    if not match:
        raise ValueError("AI did not return valid JSON")

    raw_questions = json.loads(match.group(1))
    quiz_questions = []

    for q in raw_questions:
        quiz_questions.append(
            QuizQuestionSchema(
                question=q.get("question"),
                options=q.get("options"),
                answer=q.get("answer"),
                type=q.get("type", "mcq")
            )
        )

    return quiz_questions
