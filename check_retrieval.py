
from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import build_search_index, search_documents

data = load_and_clean_data()
bm25 = build_search_index(data)

query = "What conditions must a foreigner meet to enter the UAE?"

results = search_documents(query, data, bm25, top_k=5)

print("\nTOP 5 RETRIEVED DOCUMENTS\n")

for i, result in enumerate(results, start=1):
    print(f"\nRank: {i}")
    print(f"Score: {result['score']}")
    print(f"Question: {result['question']}")
    print(f"Context: {result['context']}")
    print("-" * 60)
