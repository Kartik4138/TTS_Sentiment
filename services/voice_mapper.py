def map_emotion_to_settings(emotion: str, intensity: float):

    intensity = max(0.0, min(1.0, intensity))
    curve = intensity ** 0.6  

    if emotion in ["joy", "excitement"]:
        return {
            "stability": 0.55 - (0.35 * curve),
            "style": 0.6 + (0.4 * curve),
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.30 * curve),
            "pace": 1.0 + (0.28 * curve),
            "pause": 0,
            "volume": "medium"
        }

    elif emotion in ["sadness", "grief"]:
        return {
            "stability": 0.99,
            "style": 0.02,
            "similarity_boost": 0.85,
            "pitch": max(0.55, 1.0 - (0.45 * curve)),
            "pace": max(0.6, 1.0 - (0.5 * curve)),
            "pause": int(900 + 1200 * curve),
            "volume": "very_soft"
        }

    elif emotion == "disappointment":
        return {
            "stability": 0.9,
            "style": 0.08,
            "similarity_boost": 0.8,
            "pitch": 1.0 - (0.25 * curve),
            "pace": 1.0 - (0.25 * curve),
            "pause": int(400 + 600 * curve),
            "volume": "soft"
        }

    elif emotion in ["anger", "rage"]:
        return {
            "stability": 0.5 - (0.35 * curve),
            "style": 0.65 + (0.35 * curve),
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.25 * curve),
            "pace": 1.0 + (0.35 * curve),
            "pause": int(80 + 150 * curve),
            "volume": "medium"
        }

    elif emotion == "frustration":
        return {
            "stability": 0.65,
            "style": 0.5,
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.15 * curve),
            "pace": 1.0 + (0.2 * curve),
            "pause": 150,
            "volume": "medium"
        }

    elif emotion in ["fear", "anxiety"]:
        return {
            "stability": 0.7 - (0.25 * curve),
            "style": 0.4 + (0.3 * curve),
            "similarity_boost": 0.8,
            "pitch": 1.0 + (0.15 * curve),
            "pace": 1.0 + (0.1 * curve),
            "pause": int(400 + 500 * curve),
            "volume": "soft"
        }

    elif emotion == "panic":
        return {
            "stability": 0.45,
            "style": 0.7,
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.35 * curve),
            "pace": 1.0 + (0.45 * curve),
            "pause": 50,
            "volume": "medium"
        }

    elif emotion in ["surprise", "amazement"]:
        return {
            "stability": 0.6,
            "style": 0.7,
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.35 * curve),
            "pace": 1.0 + (0.25 * curve),
            "pause": 0,
            "volume": "medium"
        }

    elif emotion == "disgust":
        return {
            "stability": 0.8,
            "style": 0.3,
            "similarity_boost": 0.8,
            "pitch": 1.0 - (0.15 * curve),
            "pace": 1.0 - (0.1 * curve),
            "pause": 200,
            "volume": "medium"
        }

    elif emotion in ["confidence", "determination"]:
        return {
            "stability": 0.6,
            "style": 0.45,
            "similarity_boost": 0.8,
            "pitch": 1.0 + (0.05 * curve),
            "pace": 1.0 + (0.15 * curve),
            "pause": 100,
            "volume": "medium"
        }

    elif emotion == "relief":
        return {
            "stability": 0.7,
            "style": 0.4,
            "similarity_boost": 0.8,
            "pitch": 1.0 - (0.05 * curve),
            "pace": 1.0 - (0.1 * curve),
            "pause": 300,
            "volume": "soft"
        }

    elif emotion == "curiosity":
        return {
            "stability": 0.65,
            "style": 0.5,
            "similarity_boost": 0.8,
            "pitch": 1.0 + (0.12 * curve),
            "pace": 1.0 + (0.1 * curve),
            "pause": 150,
            "volume": "medium"
        }

    else:
        return {
            "stability": 0.75,
            "style": 0.3,
            "similarity_boost": 0.8,
            "pitch": 1.0,
            "pace": 1.0,
            "pause": 0,
            "volume": "medium"
        }
