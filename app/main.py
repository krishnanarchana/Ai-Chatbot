import json
from fastapi import FastAPI
from pydantic import BaseModel

from memory import get_memory, save_memory
from services.intent import classify_intent
from services.response import generate_response

app = FastAPI()

# Load data
with open("../data/data.json") as f:
    DATA = json.load(f)

class ChatRequest(BaseModel):
    message: str
    session_id: str

@app.post("/chat")
def chat(req: ChatRequest):
    query = req.message
    session_id = req.session_id
    
    history = get_memory(session_id)

    answer = generate_response(
        query=query,
        context= None,
        history=history
    )

    
    save_memory(session_id, query, answer)

    return {
        "session_id": session_id,
        "answer": answer,
        "memory": get_memory(session_id)
    }