
from datasets import load_dataset
from collections import Counter

# Load the dataset
ds = load_dataset("obadabaq/structured-uae-laws")
data = ds["train"]

print("=" * 60)
print("DATA QUALITY INSPECTION")
print("=" * 60)

# 1. Total records
print("\nTOTAL RECORDS:")
print(len(data))

# 2. Count missing values in each column
print("\nMISSING VALUES:")

columns = ["instruction", "input", "output"]

for column in columns:
    missing = sum(
        1 for value in data[column]
        if value is None or (
            isinstance(value, str) and not value.strip()
        )
    )

    print(f"{column}: {missing}")

# 3. Count records with missing questions or answers
missing_instruction = 0
missing_output = 0
complete_records = 0

for record in data:
    instruction = record["instruction"]
    output = record["output"]

    question_missing = (
        instruction is None or not instruction.strip()
    )

    answer_missing = (
        output is None or not output.strip()
    )

    if question_missing:
        missing_instruction += 1

    if answer_missing:
        missing_output += 1

    if not question_missing and not answer_missing:
        complete_records += 1

print("\nRECORD COMPLETENESS:")
print("Missing questions:", missing_instruction)
print("Missing answers:", missing_output)
print("Records with both question and answer:", complete_records)

# 4. Inspect input categories
print("\nINPUT VALUE FREQUENCY:")

input_values = Counter(
    record["input"]
    for record in data
    if record["input"] is not None
)

for value, count in input_values.most_common(15):
    print(repr(value), ":", count)

# 5. Inspect five records with questions and answers
print("\nFIVE COMPLETE RECORDS:")

shown = 0

for index, record in enumerate(data):
    instruction = record["instruction"]
    output = record["output"]

    if (
        instruction is not None
        and instruction.strip()
        and output is not None
        and output.strip()
    ):
        print(f"\nRecord index: {index}")
        print("Instruction:", instruction[:250])
        print("Input:", record["input"])
        print("Output:", output[:350])

        shown += 1

        if shown == 5:
            break

# 6. Check duplicate question-answer pairs
print("\nDUPLICATE QUESTION-ANSWER PAIRS:")

pairs = Counter()

for record in data:
    question = record["instruction"]
    answer = record["output"]

    if (
        question is not None and question.strip()
        and answer is not None and answer.strip()
    ):
        pairs[(question.strip(), answer.strip())] += 1

duplicate_pairs = sum(
    count - 1
    for count in pairs.values()
    if count > 1
)

print("Repeated question-answer occurrences:", duplicate_pairs)

print("\nINSPECTION COMPLETE")
