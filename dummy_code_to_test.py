import os
import json
from openai import AzureOpenAI
from dotenv import load_dotenv # Load environment variables from .env file

load_dotenv("env.env")  # Load environment variables from the specified .env file

subscription_key = os.getenv("AZURE_OPENAI_API_KEY")
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://ai-foundary-demo.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that helps student learn Large Language Models."
        },
        {"role": "user",
         "content": "What is Azure?"
         
         }
    ],
    max_completion_tokens=1000,
    temperature=0.7,
    top_p=0.9,
    model="gpt-4.1"
)

model_dump_response=response.model_dump()

print(json.dumps(model_dump_response, indent=2))  # Print the response in a readable format
