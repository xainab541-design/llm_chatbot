from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME")
api_key = os.getenv("api_key")
client = genai.Client(api_key=api_key)

print("Chatbot Ready! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=user_input
    )

    print("AI:", response.text)


