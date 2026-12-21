
import re
import nltk
from nltk.corpus import stopwords
from rank_bm25 import BM25Okapi

# Download the English stop-word list if it is not already available
try:
    STOP_WORDS = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    STOP_WORDS = set(stopwords.words("english"))


def tokenize(text):
    """
    Convert text into lowercase words and remove common stop words.
    """
    words = re.findall(r"\w+", text.lower())

    # Keep only meaningful words
    words = [word for word in words if word not in STOP_WORDS]

    return words


def expand_query(query):
    """
    Add related keywords to the user's query.
    """

    synonyms = {
        "visitor": ["foreigner", "international"],
        "foreigner": ["visitor", "international"],
        "documents": ["passport", "visa", "travel"],
        "document": ["passport", "visa", "travel"],
        "enter": ["entry", "admission"],
        "uae": ["state", "united arab emirates"]
    }

    words = tokenize(query)

    expanded_words = words.copy()

    for word in words:

        if word in synonyms:
            expanded_words.extend(synonyms[word])

    return expanded_words

def build_search_index(data):
    """
    Prepare our dataset and build the BM25 index.
    """
    tokenized_documents = []

    for record in data:
        question = record["question"]
        context = record["context"] or ""

        document = question + " " + context
        tokens = tokenize(document)

        tokenized_documents.append(tokens)

    bm25 = BM25Okapi(tokenized_documents)

    return bm25


def search_documents(query, data, bm25, top_k=5):
    """
    Find the top_k most relevant records for a user query.
    """
    query_tokens = expand_query(query)
    scores = bm25.get_scores(query_tokens)

    ranked_indexes = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indexes[:top_k]:
        results.append({
            "question": data[index]["question"],
            "answer": data[index]["answer"],
            "context": data[index]["context"],
            "score": float(scores[index])
        })

    return results
