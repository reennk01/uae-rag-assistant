
from app.retrieval.data_loader import load_and_clean_data
from app.retrieval.bm25_search import build_search_index, search_documents
from app.llm.prompt_builder import build_rag_prompt


data = load_and_clean_data()

bm25 = build_search_index(data)

query = "What documents does a foreign visitor need to enter the UAE?"

results = search_documents(query, data, bm25, top_k=3)

prompt = build_rag_prompt(query, results)

print(prompt)
