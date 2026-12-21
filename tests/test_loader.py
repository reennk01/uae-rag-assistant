
from app.retrieval.data_loader import load_and_clean_data

data = load_and_clean_data()

# Count records with and without context
with_context = 0
without_context = 0

for record in data:
    context = record["context"]

    if context and context.strip():
        with_context += 1
    else:
        without_context += 1

print("Total records:", len(data))
print("Records with context:", with_context)
print("Records without context:", without_context)

# Display a few examples
print("\nFirst 5 context examples:")

for i, record in enumerate(data[:5]):
    print(f"\nRecord {i + 1}:")
    print("Question:", record["question"][:100])
    print("Context:", str(record["context"])[:200])
