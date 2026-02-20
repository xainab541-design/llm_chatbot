from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage


# Load environment variables
load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME")
API_KEY = os.getenv("API_KEY")
# Create LangChain Gemini model
chat = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=API_KEY
)
print("Chatbot Ready! Type 'exit' to stop.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    response = chat.invoke([HumanMessage(content=user_input)])
    print("AI:", response.content)
