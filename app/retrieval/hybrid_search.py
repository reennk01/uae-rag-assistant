
from app.retrieval.bm25_search import search_documents
from app.retrieval.semantic_search import semantic_search


def hybrid_search(query, data, bm25, embeddings, top_k=5):

    # Get results from both retrieval methods
    bm25_results = search_documents(
        query, data, bm25, top_k=20
    )

    semantic_results = semantic_search(
        query, data, embeddings, top_k=20
    )

    combined = {}

    # Semantic similarity is our main ranking signal
    for result in semantic_results:
        question = result["question"]

        combined[question] = result.copy()
        combined[question]["semantic_score"] = result["score"]
        combined[question]["bm25_score"] = None
        combined[question]["bm25_rank"] = None

    # Give a smaller bonus to BM25 keyword matches
    for rank, result in enumerate(bm25_results, start=1):
        question = result["question"]

        if question not in combined:
            combined[question] = result.copy()
            combined[question]["semantic_score"] = 0.0
            combined[question]["bm25_score"] = result["score"]
            combined[question]["bm25_rank"] = rank
        else:
            combined[question]["bm25_score"] = result["score"]
            combined[question]["bm25_rank"] = rank

    # Calculate final ranking score
    for result in combined.values():

        semantic_score = result["semantic_score"]
        bm25_rank = result["bm25_rank"]

        bm25_bonus = 0

        if bm25_rank is not None:
            bm25_bonus = 0.01 / bm25_rank

        result["hybrid_score"] = (
            semantic_score + bm25_bonus
        )

    results = list(combined.values())

    results.sort(
        key=lambda item: item["hybrid_score"],
        reverse=True
    )

    return results[:top_k]
