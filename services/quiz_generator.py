import random
from models.quiz_schema import QuizQuestionSchema
import re

# Predefined list of planets for distractors
PLANETS = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]

def generate_fallback_mcqs(text):
    """
    Generates meaningful MCQs from a Solar System document using simple parsing.
    """
    questions = []

    # Clean text
    text = text.replace("\n", " ")

    # Largest planet
    if "largest planet" in text:
        question = "Which is the largest planet in the Solar System?"
        correct = "Jupiter"
        distractors = random.sample([p for p in PLANETS if p != correct], 3)
        options = distractors + [correct]
        random.shuffle(options)
        questions.append(QuizQuestionSchema(question=question, options=options, answer=correct, type="mcq"))

    # Mercury atmosphere
    if "Mercury is the closest planet" in text:
        question = "What is Mercury's atmosphere like?"
        correct = "Very thin"
        distractors = ["Thick", "Toxic", "No atmosphere"]
        options = distractors + [correct]
        random.shuffle(options)
        questions.append(QuizQuestionSchema(question=question, options=options, answer=correct, type="mcq"))

    # Earth supports life
    if "Earth is the only planet known to support life" in text:
        question = "Which planet is known to support life?"
        correct = "Earth"
        distractors = random.sample([p for p in PLANETS if p != correct], 3)
        options = distractors + [correct]
        random.shuffle(options)
        questions.append(QuizQuestionSchema(question=question, options=options, answer=correct, type="mcq"))

    # Jupiter Great Red Spot
    if "Jupiter is the largest planet" in text:
        question = "What notable feature does Jupiter have?"
        correct = "Great Red Spot"
        distractors = ["Olympus Mons", "Ring system", "Kuiper Belt"]
        options = distractors + [correct]
        random.shuffle(options)
        questions.append(QuizQuestionSchema(question=question, options=options, answer=correct, type="mcq"))

    return questions
