def normalize_question(question: str) -> str:
    normalized = question.strip()

    if not normalized:
        raise ValueError("Question cannot be empty")

    return normalized
