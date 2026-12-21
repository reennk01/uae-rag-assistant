# UAE RAG Assistant

A local Retrieval-Augmented Generation (RAG) question-answering assistant designed to answer questions about UAE law-related information using document retrieval and a locally running language model.

## Overview

The UAE RAG Assistant is a locally hosted AI application that allows users to ask questions about UAE law-related information through a simple chat interface.

The system retrieves relevant records from a UAE laws dataset and uses a locally running **Qwen3 1.7B** language model through Ollama to generate answers based on the retrieved legal context.

The project uses a Retrieval-Augmented Generation approach to make responses more grounded in the available information rather than relying entirely on the language model's general knowledge.

## Features

- **Local AI inference:** Uses Qwen3 1.7B through Ollama without relying on third-party LLM APIs.
- **Document retrieval:** Uses BM25 keyword-based retrieval to find relevant records.
- **Semantic search:** Uses BGE-small-en-v1.5 embeddings to explore retrieval based on semantic similarity.
- **Hybrid retrieval:** Implements a combination of BM25 and semantic search for retrieval experiments.
- **Grounded responses:** Uses retrieved legal context to guide answer generation.
- **Relevance threshold:** Helps prevent the system from answering questions when relevant information cannot be retrieved.
- **Interactive frontend:** Provides a chat interface for asking questions and viewing retrieved sources.
- **REST API:** Uses FastAPI to handle communication between the frontend and backend.
- **Containerization:** Uses Docker and Docker Compose for running the backend service.

## Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Language Model | Qwen3 1.7B |
| Local Model Runtime | Ollama |
| Keyword Retrieval | BM25 |
| Semantic Embeddings | BGE-small-en-v1.5 |
| Embedding Library | FastEmbed |
| Frontend | HTML, CSS, JavaScript |
| Containerization | Docker, Docker Compose |
| Testing | Pytest |
| Dataset | Structured UAE Laws Dataset |

## System Architecture

The application follows a Retrieval-Augmented Generation workflow.

1. The user submits a question through the frontend.
2. The frontend sends the question to the FastAPI backend.
3. BM25 retrieval searches the available dataset for relevant records.
4. A relevance threshold checks whether the retrieved results are sufficiently relevant.
5. Retrieved legal context is included in a prompt.
6. The prompt is sent to the locally running Qwen3 model through Ollama.
7. The generated answer is returned to the frontend along with retrieved source questions.

Semantic search and hybrid retrieval are also implemented and tested separately as retrieval experiments.

## Project Structure

```text
uae-rag-assistant/
│
├── app/
│   ├── llm/
│   │   ├── base.py
│   │   ├── ollama_client.py
│   │   └── prompt_builder.py
│   │
│   ├── retrieval/
│   │   ├── bm25_search.py
│   │   ├── data_loader.py
│   │   ├── semantic_search.py
│   │   └── hybrid_search.py
│   │
│   └── main.py
│
├── data/
│   └── processed/
│
├── evaluation/
│   ├── evaluate_retrieval.py
│   └── evaluation_questions.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

## Running the Project Locally

### Prerequisites

- Python 3.11
- Docker Desktop
- Ollama
- Git

### 1. Clone the repository

```bash
git clone https://github.com/reennk01/uae-rag-assistant.git
cd uae-rag-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama and download the model:

```bash
ollama pull qwen3:1.7b
```

Make sure Ollama is running locally.

### 5. Start the backend

From the project root, run:

```bash
docker compose up --build -d
```

The API will be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
http://127.0.0.1:8000/health
```

### 6. Start the frontend

Open another terminal and run:

```powershell
cd frontend
python -m http.server 5500
```

Open the following address in your browser:

```text
http://127.0.0.1:5500
```

You can now start asking questions through the chat interface.

## Testing

The project includes automated tests using Pytest.

Run the tests from the project root:

```bash
python -m pytest -v
```

Retrieval evaluation scripts are available in the `evaluation/` directory.

## Limitations

- The system's answers depend on the quality and coverage of the available dataset.
- Retrieval may return partially relevant or unrelated records.
- Semantic and hybrid retrieval have been explored separately and are not currently part of the main API answering pipeline.
- The locally running language model may occasionally generate incomplete or unsupported information.
- The system does not replace official UAE government sources or professional legal advice.

## Privacy

The application is designed to run locally. It uses Ollama for local language model inference and does not require sending questions to third-party LLM APIs.

## Disclaimer

This project is an educational and technical demonstration of Retrieval-Augmented Generation. It is not an official UAE government service and should not be used as a substitute for professional legal advice or verification through official legal sources.
