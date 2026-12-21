from app.llm.ollama_client import OllamaClient

client = OllamaClient()

answer = client.generate(
    "What is a REST API? Explain in two sentences."
)

print("Final answer:")
print(answer)