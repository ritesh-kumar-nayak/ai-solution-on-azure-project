from dotenv import load_dotenv
import os
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.ai.documentintelligence.models import AnalyzeResult


load_dotenv("env.env")
endpoint="https://docinteligence2025.cognitiveservices.azure.com/"
key=os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
file_url="https://documentstore2025.blob.core.windows.net/docstore/Ritesh_Kumar_Nayak_Resume.pdf"

client=DocumentIntelligenceClient(endpoint=endpoint, credential=AzureKeyCredential(key))
response=client.begin_analyze_document("prebuilt-read",AnalyzeDocumentRequest(url_source=file_url))
result: AnalyzeResult=response.result()
for index, para in enumerate(result.paragraphs):
    print(f"Paragraph {index+1}: {para.content}")