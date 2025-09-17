import os
import json
from openai import AzureOpenAI
from dotenv import load_dotenv # Load environment variables from .env file

load_dotenv("env.env")  # Load environment variables from the specified .env file

subscription_key = os.getenv("GPT5_API_KEY")
client = AzureOpenAI(
    api_version="2025-03-01-preview",
    azure_endpoint="https://rites-mfkgvr3x-eastus2.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

response = client.responses.create(
    input=[
        {
            "role": "system",
            "content": "You are a helpful assistant that teaches how to code."
        },
        {"role": "user",
         "content": "How can I create a simple python program to add two numbers?"
         }
    ],
    max_output_tokens=10000,
    temperature=0.7,
    top_p=0.9,
    model="gpt-5-chat",
    stream=True
)

# Streaming Response
for event in response:
    if event.type=="response.output_text.delta":
        print(event.delta, end='', flush=True)
    elif event.type=="response.output_text.done":
        print()

#print(response.output_text)