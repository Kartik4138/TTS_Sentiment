from transformers import pipeline

emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None  
)

def detect_emotion(text: str):
    results = emotion_classifier(text)[0]
    results = sorted(results, key=lambda x: x['score'], reverse=True)
    return results[0]['label'], results[0]['score']
