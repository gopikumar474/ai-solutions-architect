from fastapi import FastAPI

from app.models import ChatRequest
from app.chat_service import ask_llm

app = FastAPI()

@app.get("/health")
def health():
    return {
        "status": "UP"
    }

@app.post("/chat")
def chat(request: ChatRequest):

    answer = ask_llm(request.question)

    return {
        "question": request.question,
        "answer": answer
    }