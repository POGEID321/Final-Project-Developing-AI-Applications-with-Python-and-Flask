import requests


def emotion_detector(text_to_analyse):
    """Analyze emotions in the given text using Watson NLP service."""

    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    payload = {
        "raw_document": {
            "text": text_to_analyse
        }
    }

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    response = requests.post(url, json=payload, headers=headers)

    # Diccionario base (siempre igual)
    emotions = {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None
    }

    if response.status_code != 200:
        return emotions, response.status_code

    formatted_response = response.json()
    emotion_scores = formatted_response["emotionPredictions"][0]["emotion"]

    emotions.update(emotion_scores)
    emotions["dominant_emotion"] = max(emotion_scores, key=emotion_scores.get)

    return emotions, response.status_code


#print(emotion_detector(""))