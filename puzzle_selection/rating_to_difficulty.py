DIFFICULTIES = ("easy", "medium", "hard")


def rating_to_difficulty(rating):
    """Turns a puzzle rating into "easy", "medium" or "hard"."""
    if rating < 1200:
        return "easy"
    elif rating < 1800:
        return "medium"
    else:
        return "hard"
