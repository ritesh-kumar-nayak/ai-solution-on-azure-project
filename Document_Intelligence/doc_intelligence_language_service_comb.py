from dotenv import load_dotenv
import os
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.ai.documentintelligence.models import AnalyzeResult
from azure.ai.textanalytics import TextAnalyticsClient

# Required Services: Document Intelligence, Language Service

load_dotenv("env.env")
endpoint="https://docinteligence2025.cognitiveservices.azure.com/"
key=os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
file_url="https://documentstore2025.blob.core.windows.net/docstore/sentences_list.pdf"

client=DocumentIntelligenceClient(endpoint=endpoint, credential=AzureKeyCredential(key))
response=client.begin_analyze_document("prebuilt-read",AnalyzeDocumentRequest(url_source=file_url)) # prebuilt-read is the model id taken from the azure documentation

result : AnalyzeResult=response.result()
documents=[]        # List to hold the lines for language detection for further use in language service

for each_page in result.pages:
    for index, line in enumerate(each_page.lines):
        #print(f"Line {index+1}: {line.content}")
        documents.append(line.content)  # Appending each line to the documents list

### Using Language Service to detect language of each line
language_endpoint="https://language111112.cognitiveservices.azure.com/"
language_key=os.getenv("AZURE_LANGUAGE_SERVICE_KEY")

language_client=TextAnalyticsClient(endpoint=language_endpoint, credential=AzureKeyCredential(language_key))

language_response=language_client.analyze_sentiment(documents=documents) #providing the list of lines to the language service

for result in language_response:
    print(f"Sentiment: {result.sentences[0].sentiment} - Sentences: {result.sentences[0].text}")