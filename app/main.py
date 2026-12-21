
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import build_search_index, search_documents
from app.llm.prompt_builder import build_rag_prompt
from app.llm.ollama_client import OllamaClient


# Create the FastAPI application
app = FastAPI(
    title="UAE RAG Assistant",
    description="A local question-answering service for UAE law FAQs.",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the format of incoming questions
class QuestionRequest(BaseModel):
    question: str = Field(min_length=1)


# Load the dataset and build the search index once
print("Loading data...")
data = load_and_clean_data()

print("Building BM25 index...")
bm25 = build_search_index(data)

# Create the local LLM client
client = OllamaClient()

# Initial relevance threshold
RELEVANCE_THRESHOLD = 15


# Health-check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Question-answering endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    # Get the user's question
    query = request.question

    # Retrieve the top 3 matching documents
    results = search_documents(
        query,
        data,
        bm25,
        top_k=2
    )

    # Reject questions with low retrieval relevance
    if not results or results[0]["score"] < RELEVANCE_THRESHOLD:
        return {
            "answer": "I don't know.",
            "sources": []
        }

    # Build the prompt using retrieved context
    prompt = build_rag_prompt(query, results)

    # Generate an answer using local Ollama
    try:
        answer = client.generate(prompt)

    except TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="The language model took too long to respond."
        )

    except ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="The language model is currently unavailable."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred."
        )

    # Return the answer and its supporting retrieval results
    return {
        "answer": answer,
        "sources": [
            {
                "question": result["question"],
                "score": result["score"]
            }
            for result in results
        ]
    }
