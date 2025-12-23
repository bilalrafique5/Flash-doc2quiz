def calculate_stats(answers):
    total = len(answers)
    correct = sum(1 for a in answers if a["is_correct"])
    return total, correct, total - correct
