
from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import build_search_index, search_documents
from app.llm.prompt_builder import build_rag_prompt
from app.llm.ollama_client import OllamaClient


data = load_and_clean_data()
bm25 = build_search_index(data)

query = "Who won the FIFA World Cup in 2022?"

results = search_documents(query, data, bm25, top_k=3)

print("\nRetrieval scores:")

for result in results:
    print(result["score"], result["question"])


# Check the highest retrieval score
if not results or results[0]["score"] < 15:

    print("\nFinal Answer:")
    print("I don't know.")

else:

    # Build the prompt
    prompt = build_rag_prompt(query, results)

    # Generate the answer
    client = OllamaClient()

    print("\nGenerating answer...\n")

    answer = client.generate(prompt)

    print("Final Answer:")
    print(answer)
