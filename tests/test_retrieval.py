from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import tokenize
from app.retrieval.bm25_search import expand_query
from app.retrieval.bm25_search import build_search_index, search_documents
from app.llm.prompt_builder import build_rag_prompt


data = load_and_clean_data()

print("Total records:", len(data))

print("\nFirst 3 records:")
for i, record in enumerate(data[:3]):
    print(f"\nRecord {i + 1}")
    print("Question:", record["question"])
    print("Context:", str(record["context"])[:150])
    print("Answer:", record["answer"][:150])


def test_tokenize():
    result = tokenize("UAE passport!")

    assert result == ["uae", "passport"]


def test_expand_query():
    result = expand_query("foreign visitor")

    assert "foreign" in result
    assert "visitor" in result
    assert "foreigner" in result
    assert "international" in result

def test_search_documents():
    data = [
        {
            "question": "What documents are needed for UAE entry?",
            "answer": "A passport and visa are required.",
            "context": "Valid passport and visa."
        },
        {
            "question": "How do I renew my driving licence?",
            "answer": "Apply for licence renewal.",
            "context": "Driving licence renewal process."
        }
    ]

    bm25 = build_search_index(data)

    results = search_documents(
        "What passport is needed for entry?",
        data,
        bm25,
        top_k=1
    )

    assert len(results) == 1
    assert results[0]["question"] == "What documents are needed for UAE entry?"

def test_build_rag_prompt():
    query = "What documents are needed for UAE entry?"

    documents = [
        {
            "question": "What documents are needed?",
            "context": "A valid passport and visa are required."
        }
    ]

    prompt = build_rag_prompt(query, documents)

    assert query in prompt
    assert "A valid passport and visa are required." in prompt
    assert "Retrieved Legal Context:" in prompt