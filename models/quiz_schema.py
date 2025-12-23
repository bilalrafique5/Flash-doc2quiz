from pydantic import BaseModel
from typing import List

class QuizQuestionSchema(BaseModel):
    question: str
    options: List[str]
    answer: str
