
import json
from pathlib import Path
from datasets import load_dataset


# Find the main project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Location where cleaned data will be stored
DATA_FILE = PROJECT_ROOT / "data" / "processed" / "cleaned_data.json"


def load_and_clean_data():

    # STEP 1: Check whether cleaned data already exists
    if DATA_FILE.exists():

        print("Loading cleaned data from local JSON file...")

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    # STEP 2: Download dataset if JSON file does not exist
    print("Downloading dataset from Hugging Face...")

    ds = load_dataset("obadabaq/structured-uae-laws")

    cleaned_data = []

    # STEP 3: Filter incomplete records
    for record in ds["train"]:

        question = record["instruction"]
        answer = record["output"]

        if not question or not question.strip():
            continue

        if not answer or not answer.strip():
            continue

        cleaned_data.append({
            "question": question.strip(),
            "answer": answer.strip(),
            "context": record["input"]
        })

    # STEP 4: Create the folder if it doesn't exist
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    # STEP 5: Save cleaned records as JSON
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(cleaned_data, file, ensure_ascii=False, indent=4)

    print("Cleaned data saved successfully!")

    return cleaned_data
