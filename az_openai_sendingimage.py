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

# Example of sending an image
with open("img.jpg", "rb") as image_file:
    image_details = base64.b64encode(image_file.read()).decode('utf-8')     # Reads and encodes the image

# Here, we create a chat completion request with an image
# The image is sent as a base64 encoded string in the message content
response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that helps to describe images."
        },
        {"role": "user",
         
         "content": [
             {
                 "type": "text",
                 "text": "Give a detailed description of the following image.",
             },
             {
                 "type": "image_url",
                 "image_url": {
                     "url": f"data:image/jpeg;base64,{image_details}"
                 }
             }
             
         ]

         
         }
    ],
    max_completion_tokens=1000,
    temperature=0.7,
    model="gpt-4.1"
)
print(response.choices[0].message.content)  # Print the response content

# model_dump_response=response.model_dump()

# print(json.dumps(model_dump_response, indent=2))  # Print the response in a readable format
