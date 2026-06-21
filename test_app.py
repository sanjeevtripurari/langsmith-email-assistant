from fastapi import FastAPI

# from fastapi import FastAPI

from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

print("STEP 1")

from langchain_google_genai import ChatGoogleGenerativeAI

print("STEP 2")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

print("STEP 3")

from langchain.prompts import PromptTemplate

print("STEP 4")

with open("prompts/email_prompt.txt") as f:
    template = f.read()

print("STEP 5")

prompt = PromptTemplate(
    input_variables=["email"],
    template=template
)

print("STEP 6")

from langchain_core.output_parsers import StrOutputParser

chain = (
    prompt
    | llm
    | StrOutputParser()
)

print("STEP 7")

"""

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

    """