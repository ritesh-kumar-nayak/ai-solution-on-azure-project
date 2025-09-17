# Install content safety package
# pip install azure.ai.contentsafety
from dotenv import load_dotenv # Load environment variables from .env file
import os
from azure.ai.contentsafety import ContentSafetyClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.contentsafety.models import AnalyzeImageOptions, ImageData

load_dotenv("env.env") # Load environment variables from .env file
endpoint="https://ai-content-safety-1999.cognitiveservices.azure.com/"
key=os.getenv("AZURE_AI_CONTENT_SAFETY_KEY")
client = ContentSafetyClient(endpoint=endpoint, credential=AzureKeyCredential(key))
with open("image.jpg", "rb") as image_file:
    request = AnalyzeImageOptions(image=ImageData(content=image_file.read()))
response = client.analyze_image(request)

print(response)
