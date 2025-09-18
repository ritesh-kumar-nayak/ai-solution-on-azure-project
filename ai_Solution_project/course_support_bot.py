import requests
import os
import json
from dotenv import load_dotenv

load_dotenv("env.env")


endpoint="https://languageforproject1.cognitiveservices.azure.com/language/:query-knowledgebases?projectName=KnowledgeBase&api-version=2021-10-01&deploymentName=production"

api_key=os.getenv("KNOWLEDGE_BASE_API_KEY") #api key is stored in env.env file

headers = {
    "Ocp-Apim-Subscription-Key": api_key,
    "Content-Type": "application/json"
}


def ask_question_answer(question: str):
    data={
        "question": question,
        "top": 1
    }
    response=requests.post(endpoint, headers=headers, json=data)
    result=response.json()
    return result["answers"][0]

print("I am your course support bot. Ask me a question about the course.(Type 'exit' to quit)")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    answer = ask_question_answer(user_input)
    print(f"Bot:, {answer}")

#At this moment, the above snippet will enable you to ask a question and get a respective answer in your Python terminal on your local machine.