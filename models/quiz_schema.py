from pydantic import BaseModel
from typing import List

class QuizQuestionSchema(BaseModel):
    question: str
    options: List[str] = None  # Optional for direct-answer questions
    answer: str
    type: str = "mcq"  # "mcq" or "qa"
