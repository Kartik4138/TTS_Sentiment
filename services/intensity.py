INTENSIFIERS = ["very", "extremely", "absolutely", "incredibly", "so", "really"]

def calculate_linguistic_intensity(text: str):
    score = 0

    score += text.count("!") * 0.1

    words = text.split()
    caps_words = [w for w in words if w.isupper() and len(w) > 2]
    score += len(caps_words) * 0.15

    for word in words:
        if word.lower() in INTENSIFIERS:
            score += 0.1

    return min(score, 1.0)

def compute_final_intensity(confidence: float, linguistic_score: float):
    return min(1.0, (confidence * 0.6) + (linguistic_score * 0.4))