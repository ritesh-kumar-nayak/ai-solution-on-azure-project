import os
import requests
from openai import AzureOpenAI
from dotenv import load_dotenv # Load environment variables from .env file

load_dotenv("env.env")  # Load environment variables from the specified .env file

subscription_key = os.getenv("AZURE_OPENAI_API_KEY")
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://ai-foundary-demo.cognitiveservices.azure.com/",
    api_key=subscription_key,
)

prompt = "Generate an image of a futuristic city skyline at sunset."
deploymenet_name = "dall-e-3"

response = client.images.generate(
    prompt=prompt,
    n=1,
    size="1024x1024",
    quality="standard",
    response_format="url",
    model=deploymenet_name
)

image_url = response.data[0].url
print(f"Generated image URL: {image_url}")

# Download the generated image
image_response = requests.get(image_url)
if image_response.status_code == 200:
    with open("generated_image.jpg", "wb") as f:
        f.write(image_response.content)
    print("Image downloaded successfully.")
else:
    print("Failed to download image.")