import requests, json 

def emotion_detector(text_to_analyse):  # Define a function named sentiment_analyzer that takes a string input (text_to_analyse)
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    myobj = { "raw_document": { "text": text_to_analyse } }  # Create a dictionary with the text to be analyzed
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(url, json = myobj, headers=header)  # Send a POST request to the API with the text and header

    if response.status_code == 200:
        formatted_response = json.loads(response.text) 
        # output : {'emotionPredictions': [{'emotion': {'anger': 0.0084216595, 'disgust': 0.009311094, 'fear': 0.033965938, 'joy': 0.98084784, 'sadness': 0.022029689}, 
        anger = formatted_response['emotionPredictions'][0]['emotion']['anger']
        disgust = formatted_response['emotionPredictions'][0]['emotion']['disgust']
        fear = formatted_response['emotionPredictions'][0]['emotion']['fear']
        joy = formatted_response['emotionPredictions'][0]['emotion']['joy']
        sadness = formatted_response['emotionPredictions'][0]['emotion']['sadness']
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        dominant_emotion = max(emotions, key=emotions.get)
    if response.status_code == 400: 
        anger = None
        disgust = None
        fear = None
        joy = None
        sadness = None
        emotions = None
        dominant_emotion = None
    else:
        anger = None
        disgust = None
        fear = None
        joy = None
        sadness = None
        emotions = None
        dominant_emotion = None
    
    return {'anger': anger, 'disgust': disgust, 'fear': fear, 'joy': joy, 'sadness': sadness, 'dominant_emotion': dominant_emotion}