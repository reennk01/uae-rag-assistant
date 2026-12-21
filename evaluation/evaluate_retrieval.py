
from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import build_search_index, search_documents
from evaluation.evaluation_questions import evaluation_questions


# Load data and build the BM25 index
data = load_and_clean_data()
bm25 = build_search_index(data)

hits_at_3 = 0
hits_at_5 = 0

for test in evaluation_questions:

    query = test["query"]
    relevant_indexes = test["relevant_indexes"]

    # Search for the top 5 records
    results = search_documents(query, data, bm25, top_k=5)

    retrieved_indexes = []

    # Display results and find their original indexes
    print("\nQuery:", query)

    for rank, result in enumerate(results, start=1):

        index = next(
            i for i, record in enumerate(data)
            if record["question"] == result["question"]
        )

        retrieved_indexes.append(index)

        print(f"\nRank {rank}")
        print("Dataset index:", index)
        print("Score:", round(result["score"], 4))
        print("Question:", result["question"])

    # Display the comparison once, outside the loop
    print("\nRetrieved indexes:", retrieved_indexes)
    print("Expected indexes:", relevant_indexes)

    # Calculate hits
    if any(i in relevant_indexes for i in retrieved_indexes[:3]):
        hits_at_3 += 1

    if any(i in relevant_indexes for i in retrieved_indexes[:5]):
        hits_at_5 += 1


# Calculate hit rates
total = len(evaluation_questions)

print("\n-------------------------")
print("Total evaluation questions:", total)
print("Hit Rate@3:", hits_at_3 / total)
print("Hit Rate@5:", hits_at_5 / total)
print("-------------------------")
