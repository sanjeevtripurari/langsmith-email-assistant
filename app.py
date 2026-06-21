from fastapi import FastAPI

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

with open("prompts/email_prompt.txt") as f:
    template = f.read()

prompt = PromptTemplate(
    input_variables=["email"],
    template=template
)

chain = (
    prompt
    | llm
    | StrOutputParser()
)

@app.post("/analyze")
def analyze(payload: dict):

    email = payload["email"]

    result = chain.invoke({
        "email": email
    })

    return {
        "result": result
    }
