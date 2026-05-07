# 🤖 AI HR Chatbot

A FastAPI-based AI chatbot for HR queries with memory, LLaMA integration, and a simple Retrieval-Augmented Generation (RAG) pipeline.

---

## ⚙️ Setup Instructions

Follow these steps to run the AI HR Chatbot locally.

---

## ⚙️ Setup Instructions

Follow these steps to run the AI HR Chatbot locally.

---

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd Ai-Chatbot
```

---

### 2. Create a Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

Install all required Python packages using `requirements.txt`.

```bash
pip install -r requirements.txt
```

---

### 4. Install and Run Ollama

Download and install Ollama from:

https://ollama.com

Then pull and run the LLaMA 3 model:

```bash
ollama run llama3
```

Make sure Ollama is running on:

```bash
http://localhost:11434
```

---

### 5. Run the FastAPI Server

```bash
uvicorn main:app --reload
```

---

### 6. Open Swagger API Documentation

```bash
http://127.0.0.1:8000/docs
```

Use Swagger UI to test chatbot APIs.

---

### 7. (Optional) Open Simple Chat UI

If the frontend UI is enabled:

```bash
http://127.0.0.1:8000/
```

---

## 📦 requirements.txt

```bash
# FastAPI backend
fastapi
uvicorn

# HTTP requests for Ollama API
requests

# RAG / Embeddings
sentence-transformers
transformers

# Vector similarity search
faiss-cpu

# ML dependencies
torch
numpy
scikit-learn
pillow
```

---

## ✅ Project Ready

The system is now ready for:

- HR chatbot queries
- RAG-based retrieval
- Conversational memory
- Ollama + LLaMA responses
- Swagger API testing
- Basic web UI interaction

## Getting started

Let's look at the few images from the project

#### Starting the server
To start the server 
```bash
  uvicorn main:app --reload
```
![AI HR Chatbot Architecture](images/start.png)
### Sending User query in FAST API Swagger
![AI HR Chatbot Architecture](images/request.png)
### Response from System in FAST API Swagger
![AI HR Chatbot Architecture](images/response.png)
### Response from System in UI
![AI HR Chatbot Architecture](images/ui_response.png)


## ✨ Features

- HR intent detection (leave, payroll, job, workforce)
- Conversational memory (session-based)
- LLaMA (Ollama) for responses
- Context-aware replies
- FastAPI + Swagger testing
- Semantic search using embeddings (RAG)

---

## 🧠 Architecture

The system follows a hybrid AI pipeline combining memory, retrieval, and LLM reasoning:

                ┌────────────────────┐
                │    User Query      │
                └─────────┬──────────┘
                          ↓
          ┌────────────────────────────┐
          │  Session Memory Layer      │
          │ (Chat History Storage)     │
          └─────────┬──────────────────┘
                    ↓
    ┌──────────────────────────────────┐
    │        RAG Retrieval Layer       │
    │ (FAISS Vector Similarity Search)│
    └─────────┬────────────────────────┘
              ↓
    ┌──────────────────────────────────┐
    │     Context Injection Layer      │
    │ (Relevant HR Knowledge Added)    │
    └─────────┬────────────────────────┘
              ↓
    ┌──────────────────────────────────┐
    │   Prompt Engineering Layer       │
    │ (Context + Memory + Query)       │
    └─────────┬────────────────────────┘
              ↓
    ┌──────────────────────────────────┐
    │   LLM (LLaMA 3 via Ollama)       │
    │   Response Generation            │
    └─────────┬────────────────────────┘
              ↓
    ┌──────────────────────────────────┐
    │      Final HR Response           │
    └──────────────────────────────────┘



---

## 🧩 Components

### 🧠 Memory Layer
- Stores session-based chat history
- Enables multi-turn conversations

### 🔎 RAG Layer
- Converts HR data into embeddings
- Uses FAISS for semantic search
- Retrieves top-k relevant HR knowledge chunks

### 🤖 LLM Layer
- Generates final response using:
  - Retrieved HR knowledge
  - Conversation history
  - System prompt constraints

---

## 🧠 AI Usage

### 1. Intent Understanding (Legacy + optional)
- Rule-based classification
- LLM-based fallback classification

### 2. Retrieval-Augmented Generation (RAG)
- Converts HR policy data into embeddings
- Retrieves relevant context using semantic similarity

### 3. Response Generation
- LLM generates answers using:
  - Retrieved HR knowledge
  - Conversation history
  - System prompt constraints

### 4. Memory Handling
- Session-based memory stores conversation history
- Improves multi-turn contextual responses

---

## 📌 Assumptions

- HR data is small and stored in `data.json`
- Single LLM instance (LLaMA 3 via Ollama)
- No authentication system implemented
- Memory is in-memory (not persistent database)
- FAISS index is rebuilt on startup
- System assumes English language queries
- Designed for prototype / learning / demo purposes (not production scale)

---

## 🛠 Tech Stack

- **Backend:** FastAPI  
- **LLM:** LLaMA 3 (via Ollama)  
- **RAG:** SentenceTransformers + FAISS  
- **Embeddings Model:** all-MiniLM-L6-v2  
- **Vector Search:** FAISS (in-memory index)  
- **Language:** Python 3.10+  
- **Frontend (optional):** HTML  

---




