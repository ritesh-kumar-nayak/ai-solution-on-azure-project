import os
from dotenv import load_dotenv # Load environment variables from .env file

load_dotenv("env.env")  # Load environment variables from the specified .env file

print(os.getenv("AZURE_OPENAI_API_KEY"))