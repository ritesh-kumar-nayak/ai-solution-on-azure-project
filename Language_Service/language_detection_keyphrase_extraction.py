from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
import os
import json
from dotenv import load_dotenv

load_dotenv("env.env")

endpoint="https://language-service1999.cognitiveservices.azure.com/"
key=os.getenv("AZURE_LANGUAGE_SERVICE_KEY")

client=TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

documents = [
    "ତୁମ ନାମ କଣ",
    "Bonjour le monde!",
    "Hola, mundo!",
    "I have been working with HCLTech on DevOps with AIML"
]

response=client.detect_language(documents=documents)    #for detecting the language
response_keyphrases=client.extract_key_phrases(documents=documents) #for extracting key phrases
response_analyze_sentiment=client.analyze_sentiment(documents=documents) #for sentiment analysis
response_recognize_entities=client.recognize_entities(documents=documents) #for entity recognition
#print(response)
#print(response_keyphrases)
#print(response_analyze_sentiment)
print(response_recognize_entities)