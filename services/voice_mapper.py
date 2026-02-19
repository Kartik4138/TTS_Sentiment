def map_emotion_to_settings(emotion: str, intensity: float):

    intensity = max(0.0, min(1.0, intensity))
    curve = intensity ** 0.5

    if emotion == "joy":
        return {
            "stability": 0.6 - (0.4 * curve),
            "style": 0.5 + (0.45 * curve),
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.28 * curve),
            "pace": 1.0 + (0.22 * curve),
            "pause": 0,
            "volume": "medium"
        }

    elif emotion == "sadness":
        return {
            "stability": 0.995,
            "style": 0.01,
            "similarity_boost": 0.85,
            "pitch": max(0.55, 1.0 - (0.45 * curve)),
            "pace": max(0.6, 1.0 - (0.5 * curve)),
            "pause": int(900 + 1200 * curve),
            "volume": "very_soft"
        }

    elif emotion == "anger":
        return {
            "stability": 0.55 - (0.35 * curve),
            "style": 0.6 + (0.35 * curve),
            "similarity_boost": 0.75,
            "pitch": 1.0 + (0.28 * curve),
            "pace": 1.0 + (0.35 * curve),
            "pause": int(80 + 120 * curve),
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
