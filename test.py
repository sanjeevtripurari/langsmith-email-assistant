from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

print("before llm")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

print("after llm")