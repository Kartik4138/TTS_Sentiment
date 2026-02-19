from transformers import pipeline

emotion_classifier = pipeline(
    "text-classification",
    model="cardiffnlp/twitter-roberta-base-emotion",
    top_k=None  
)

def detect_emotion(text: str):
    results = emotion_classifier(text)[0]
    results = sorted(results, key=lambda x: x['score'], reverse=True)
    return results[0]['label'], results[0]['score']
