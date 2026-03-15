from transformers import pipeline

# Load emotion classification model
classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def detect_emotion(text):

    results = classifier(text)[0]

    # Find highest scoring emotion
    top_emotion = max(results, key=lambda x: x["score"])

    emotion = top_emotion["label"]
    confidence = top_emotion["score"]

    return emotion, confidence