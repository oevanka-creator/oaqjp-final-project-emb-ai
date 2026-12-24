import requests, json
def emotion_detector(text_to_analyze):
    URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    Headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    Input_json = { "raw_document": { "text": text_to_analyze } }


    response = requests.post(URL, json=Input_json, headers=Headers)

    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        emotion_list = formatted_response['emotionPredictions'][0]['emotion']

        max_score, max_emo = 0, ''
        for emo, score in emotion_list.items():
            if score > max_score:
                max_score, max_emo = score, emo
        emotion_list["dominant_emoton"] = max_emo
        return emotion_list
    else:
        return {}

print(emotion_detector("I am so happy I am doing this"))

