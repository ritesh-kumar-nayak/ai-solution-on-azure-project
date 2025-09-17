import os
import json
import base64
from openai import AzureOpenAI
from dotenv import load_dotenv # Load environment variables from .env file

load_dotenv("env.env")  # Load environment variables from the specified .env file

subscription_key = os.getenv("AZURE_OPENAI_API_KEY")
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://ai-foundary-demo.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

# Example of sending a code snippet

file_path = "dummy_code_to_test.py"  # Path to the code snippet file
with open(file_path, "r", encoding="utf-8") as f:
    code_snippet = f.read()

# Here, we create a chat completion request with the code snippet
response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that helps to explain code snippets."
        },
        {
            "role": "user",
            "content": f"Please explain the following code snippet:\n\n{code_snippet}"
        }
    ],
    max_completion_tokens=1000,
    temperature=0.7,
    model="gpt-4.1"
)
print(response.choices[0].message.content)  # Print the response content

# model_dump_response=response.model_dump()

# print(json.dumps(model_dump_response, indent=2))  # Print the response in a readable format
