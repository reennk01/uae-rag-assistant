
from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import build_search_index
from app.retrieval.semantic_search import build_semantic_index
from app.retrieval.hybrid_search import hybrid_search

data = load_and_clean_data()

print("Building BM25 index...")
bm25 = build_search_index(data)

print("Loading semantic embeddings...")
embeddings = build_semantic_index(data)


queries = [
    "What conditions must a foreigner meet to enter the UAE?",
    "What should a foreigner do if their passport is lost or damaged in the UAE?",
    "How long should a passport be valid before travelling to the UAE?",
    "What are the requirements for a UAE residence permit?"
]

for query in queries:

    print("\n" + "=" * 70)
    print(f"QUESTION: {query}")
    print("=" * 70)

    results = hybrid_search(
        query, data, bm25, embeddings, top_k=3
    )

    for i, result in enumerate(results, start=1):

        print(f"\nRank: {i}")
        print(f"Hybrid score: {result['hybrid_score']:.4f}")
        print(f"Question: {result['question']}")
        print(f"Context: {result['context'][:500]}")
        print("-" * 60)
