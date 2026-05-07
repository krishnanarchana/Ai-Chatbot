import json
from fastapi import FastAPI
from pydantic import BaseModel

from memory import get_memory, save_memory
from services.intent import classify_intent
from services.response import generate_response

from fastapi.responses import HTMLResponse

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

@app.get("/", response_class=HTMLResponse)
def home():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>HR Chatbot</title>
        <style>
            body {
                font-family: Arial;
                margin: 40px;
                background: #f5f5f5;
            }
            #chatbox {
                width: 500px;
                height: 400px;
                border: 1px solid #ccc;
                padding: 10px;
                overflow-y: scroll;
                background: white;
            }
            input {
                width: 400px;
                padding: 10px;
            }
            button {
                padding: 10px;
            }
        </style>
    </head>

    <body>

        <h2>HR Chatbot (RAG + Memory)</h2>

        <div id="chatbox"></div>

        <br/>

        <input id="msg" placeholder="Type message..." />
        <button onclick="sendMessage()">Send</button>

        <script>

            const session_id = "user1";

            async function sendMessage() {

                let msg = document.getElementById("msg").value;

                document.getElementById("chatbox").innerHTML +=
                    "<p><b>You:</b> " + msg + "</p>";

                const response = await fetch("/chat", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        session_id: session_id,
                        message: msg
                    })
                });

                const data = await response.json();

                document.getElementById("chatbox").innerHTML +=
                    "<p><b>Bot:</b> " + data.answer + "</p>";

                document.getElementById("msg").value = "";

            }

        </script>

    </body>
    </html>
    """