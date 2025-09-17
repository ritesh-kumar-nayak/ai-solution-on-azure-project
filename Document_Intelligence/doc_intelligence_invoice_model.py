from dotenv import load_dotenv
import os
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.ai.documentintelligence.models import AnalyzeResult


load_dotenv("env.env")
endpoint="https://docinteligence2025.cognitiveservices.azure.com/"
key=os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
file_url="https://documentstore2025.blob.core.windows.net/docstore/RITESH NAYAK_JAWA_Invoice.pdf"

client=DocumentIntelligenceClient(endpoint=endpoint, credential=AzureKeyCredential(key))
response=client.begin_analyze_document("prebuilt-invoice",AnalyzeDocumentRequest(url_source=file_url)) # prebuilt-invoice is the model id taken from the azur documentation

result=response.result()

for index, invoice in enumerate(result.documents):
    print(f"Address : {invoice.fields.get('CustomerAddress').get('content')} ")