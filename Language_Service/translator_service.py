import os
import json
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.translation.text import TextTranslationClient, TranslatorCredential
from azure.ai.translation.text.models import InputTextItem

load_dotenv("env.env")

endpoint="https://api.cognitive.microsofttranslator.com/"
key=os.getenv("AZURE_TRANSLATOR_SERVICE_KEY")
region="eastus"

credential=TranslatorCredential(key, region)
client=TextTranslationClient(endpoint=endpoint, credential=credential)

source_language="en"
target_language=["or"]
input_text="Hello, How are you?"

documents=[
    InputTextItem(text=input_text)
]

response=client.translate(content=documents, from_parameter=source_language, to=target_language)

print(f"Translated Text:{response[0].translations[0].text}")