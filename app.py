from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import requests
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings


app = FastAPI()

# Load Vector DB
embedding = SentenceTransformerEmbeddings(
    model_name="all-miniLM-L6-v2"
)

db = Chroma(
    persist_directory="db",
    embedding_function=embedding
)

OLLAMA_URL = "http://localhost:11434/api/generate"

class ChatRequest(BaseModel):
    query: str

# Serve UI
app.mount("/ui", StaticFiles(directory="static", html=True), name="static")
@app.post("/chat")
def chat(req: ChatRequest):
    query = req.query

    # 1. Ambil konteks dari Vector DB
    docs = db.similarity_search(query, k=7)
    context = "\n".join(d.page_content for d in docs)

    # 2. Prompt khusus Gemma 2B (Anti Halu)
    prompt = f"""
gunakan konteks berikut untuk menjawab pertanyaan.
jika jawaban tidak eksplisit, rangkum dari konteks yang paling relevan.
jika benar-benar tidak ada, jawab: "saya tidak menemukan informasi tersebut."

konteks:
{context}

Pertanyaan:
{query}

Jawaban:
    """

    # 3. Panggil Gemma 2B (local)
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "gemma:2b-instruct",
            "prompt": prompt,
            "temperature": 0.2,
            "stream": False
        },
        timeout=120
    )

    data = response.json()

    answer = ""
    if "response" in data and data["response"]:
        answer = data["response"]
    elif "message" in data and "content" in data["message"]:
        answer = data["message"]["content"]
    else:
        answer = str(data)
    
    return {"answer": answer}

