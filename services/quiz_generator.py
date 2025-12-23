import random
from models.quiz_schema import QuizQuestionSchema

def generate_quiz(text, num_questions=5):
    sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 20]
    questions = []

    for _ in range(min(num_questions, len(sentences))):
        sentence = random.choice(sentences)

        # Select a word to turn into the answer
        words = [w.strip(".,") for w in sentence.split() if len(w) > 3]
        if not words:
            continue
        answer = random.choice(words)

        # Create question text
        question = sentence.replace(answer, "_____")

        # Generate 3 random incorrect options
        wrong_options = random.sample([w for w in words if w != answer], min(3, len(words)-1)) if len(words) > 1 else ["Option1","Option2","Option3"]
        options = wrong_options + [answer]
        random.shuffle(options)

        # Make option labels a, b, c, d
        labeled_options = [f"{opt}" for opt in options]

        questions.append(
            QuizQuestionSchema(
                question=question,
                options=labeled_options,
                answer=answer
            )
        )

    return questions
