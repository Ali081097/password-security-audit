import re

def check_policy(password: str, common_words: set):
    reasons = []

    if len(password) < 8:
        reasons.append("Too short (<8)")

    if not re.search(r"[A-Z]", password):
        reasons.append("Missing uppercase letter")

    if not re.search(r"[a-z]", password):
        reasons.append("Missing lowercase letter")

    if not re.search(r"[0-9]", password):
        reasons.append("Missing digit")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        reasons.append("Missing symbol")

    lower = password.lower()
    for word in common_words:
        if word in lower:
            reasons.append("Contains common word")
            break

    return reasons