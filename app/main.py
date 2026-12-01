from fastapi import FastAPI

app= FastAPI(title="UAE RAG ASSISTANT")

@app.get("/health")
def health():
    return{"status": "ok"}