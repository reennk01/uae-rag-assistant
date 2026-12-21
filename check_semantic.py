
from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.semantic_search import (
    build_semantic_index,
    semantic_search
)

data = load_and_clean_data()

embeddings = build_semantic_index(data)

query = "How long should a passport be valid before travelling to the UAE?"

results = semantic_search(
    query, data, embeddings, top_k=5
)

print("\nTOP 5 SEMANTIC SEARCH RESULTS\n")

for i, result in enumerate(results, start=1):
    print(f"\nRank: {i}")
    print(f"Score: {result['score']:.4f}")
    print(f"Question: {result['question']}")
    print(f"Context: {result['context']}")
    print("-" * 60)
