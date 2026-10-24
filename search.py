
from pathlib import Path

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Project folders
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "documents.txt"


def build_search_engine():
    # Read documents
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Documents file nahi mili: {DATA_FILE}"
        )

    with DATA_FILE.open("r", encoding="utf-8") as file:
        texts = [
            line.strip()
            for line in file
            if line.strip()
        ]

    if not texts:
        raise ValueError("documents.txt khali hai.")

    # Har text ko Document object banayein
    documents = [
        Document(
            page_content=text,
            metadata={"source": "documents.txt"}
        )
        for text in texts
    ]

    # Embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Documents ko vector database mein index karein
    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    return vector_store


def search_documents(vector_store, query, k=3):
    # Meaning ke mutabiq relevant documents search karein
    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results


if __name__ == "__main__":
    print("Semantic Search Engine start ho raha hai...")

    vector_store = build_search_engine()

    print("Search Engine ready hai!")

    while True:
        query = input("\nApna search question likhein (exit to stop): ")

        if query.strip().lower() == "exit":
            print("Search engine band ho raha hai.")
            break

        if not query.strip():
            print("Pehle apna question likhein.")
            continue

        results = search_documents(vector_store, query)

        print("\nRelevant Results:")

        for number, document in enumerate(results, start=1):
            print(f"\n{number}. {document.page_content}")
