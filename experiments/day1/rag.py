import json

with open("documents.json") as f:
    documents_file = json.load(f)

documents = []
for course in documents_file:
    for doc in course["documents"]:
        doc["course"] = course["course"]
        documents.append(doc)

import minsearch

index = minsearch.Index(
    text_fields=["question", "text", "section"],
    keyword_fields=["course"]
)
index.fit(documents)

def search(query):
    return index.search(
        query,
        filter_dict={"course": "data-engineering-zoomcamp"},
        boost_dict={"question": 3},
        num_results=5
    )

results = search("I just found out about the course, can I still join?")
prompt_template = """
You're a course teaching assistant.
Answer the QUESTION using only the facts in the CONTEXT below.
If the CONTEXT doesn't contain the answer, reply exactly: "I don't know."
Do not mention the word CONTEXT. Answer in 2-3 short sentences.

QUESTION: {question}

CONTEXT:
{context}
""".strip()

def build_prompt(query, search_results):
    context = ""
    for doc in search_results:
        context += f"section: {doc['section']}\nquestion: {doc['question']}\nanswer: {doc['text']}\n\n"
    return prompt_template.format(question=query, context=context)

query = "I just found out about the course, can I still join?"
prompt = build_prompt(query, search(query))

import re
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def llm(prompt):
    response = client.chat.completions.create(
        model="qwen3:8b",
        messages=[{"role": "user", "content": prompt + " /no_think"}]
    )
    answer = response.choices[0].message.content
    return re.sub(r"<think>.*?</think>", "", answer, flags=re.DOTALL).strip()

def rag(query):
    search_results = search(query)               # 1. Retrieve
    prompt = build_prompt(query, search_results) # 2. Augment
    answer = llm(prompt)                         # 3. Generate
    return answer

questions = [
    "I just found out about the course, can I still join?",
    "How do I run Kafka with Docker?",
    "What is the capital of France?",
]

for q in questions:
    print("Q:", q)
    print("A:", rag(q))
    print("-" * 40)