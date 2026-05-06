import json
from fastapi import FastAPI
from pydantic import BaseModel

from services.intent import classify_intent
from services.response import generate_response

app = FastAPI()

# Load data
with open("../data/data.json") as f:
    DATA = json.load(f)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    query = req.message

    intent = classify_intent(query)

    context = DATA.get(intent)


    if context is None:
      context = "No specific HR data found."

    answer = generate_response(query, context)

    return {
        "intent": intent,
        "answer": answer
    }