# Install content safety package
# pip install azure.ai.contentsafety
from dotenv import load_dotenv # Load environment variables from .env file
import os
from azure.ai.contentsafety import ContentSafetyClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.contentsafety.models import AnalyzeTextOptions

load_dotenv("env.env") # Load environment variables from .env file
endpoint="https://ai-content-safety-1999.cognitiveservices.azure.com/"
key=os.getenv("AZURE_AI_CONTENT_SAFETY_KEY")
txt="I am feeling lonely, I want to end it all."
client = ContentSafetyClient(endpoint=endpoint, credential=AzureKeyCredential(key))
request = AnalyzeTextOptions(text=txt)
response = client.analyze_text(request)

print(response)
