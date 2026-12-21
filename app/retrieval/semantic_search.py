
import math
import pickle
from pathlib import Path

from fastembed import TextEmbedding


embedding_model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CACHE_FILE = PROJECT_ROOT / "data" / "processed" / "semantic_embeddings.pkl"


def build_semantic_index(data):

    # Reuse saved embeddings if available
    if CACHE_FILE.exists():
        print("Loading saved semantic embeddings...")

        with open(CACHE_FILE, "rb") as file:
            return pickle.load(file)

    documents = []

    for record in data:
        text = (
            f"Question: {record['question']}\n"
            f"Legal Context: {(record['context'] or '')[:1500]}"
        )
        documents.append(text)

    embeddings = []

    batch_size = 100

    print("Generating document embeddings...")

    for start in range(0, len(documents), batch_size):
        batch = documents[start:start + batch_size]

        batch_embeddings = list(
            embedding_model.embed(batch, batch_size=16)
        )

        embeddings.extend(batch_embeddings)

        completed = min(start + batch_size, len(documents))
        print(f"Processed {completed}/{len(documents)} records")

    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(CACHE_FILE, "wb") as file:
        pickle.dump(embeddings, file)

    print("Semantic embeddings saved successfully!")

    return embeddings


def semantic_search(query, data, embeddings, top_k=5):

    query_embedding = list(
        embedding_model.query_embed(query)
    )[0]

    results = []

    for i, document_embedding in enumerate(embeddings):

        dot_product = sum(
            a * b for a, b in zip(query_embedding, document_embedding)
        )

        query_norm = math.sqrt(sum(a * a for a in query_embedding))
        document_norm = math.sqrt(sum(a * a for a in document_embedding))

        if query_norm == 0 or document_norm == 0:
            score = 0
        else:
            score = dot_product / (query_norm * document_norm)

        results.append({
            "question": data[i]["question"],
            "answer": data[i]["answer"],
            "context": data[i]["context"],
            "score": float(score)
        })

    results.sort(key=lambda item: item["score"], reverse=True)

    return results[:top_k]
