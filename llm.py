import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(Path(__file__).resolve().with_name(".env"))

url = os.getenv("MODEL_PROXY_URL")
api_key = os.getenv("MODEL_PROXY_API_KEY")
model = os.getenv("LLM_DEFAULT")

base_url = url.rstrip("/")

if not base_url.endswith("/openapi"):
    base_url += "/openapi"

llm = ChatOpenAI(
    model=model,
    api_key=api_key,
    base_url=base_url,
    max_retries=0
)


def generate_response(query, context):

    messages = [
        ("system", """
        You are a YouTube video assistant.
        Answer using only the supplied transcript context.
        If the answer is unavailable, say so.
        """),
        ("human", f"Context:\n{context}\n\nQuestion:\n{query}")
    ]

    response = llm.invoke(messages)

    return response.content
