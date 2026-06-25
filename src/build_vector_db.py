from pathlib import Path
import json

import chromadb
from sentence_transformers import SentenceTransformer


CHUNKS_PATH = Path("data/processed/chunks.json")
CHROMA_PATH = "data/chroma_db"
COLLECTION_NAME = "sg_gov_schemes"


def main():
    chunks = json.loads(CHUNKS_PATH.read_text(encoding="utf-8"))

    print(f"Loaded {len(chunks)} chunks")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    client = chromadb.PersistentClient(path=CHROMA_PATH)

    # Rebuild collection from scratch each time
    try:
        client.delete_collection(COLLECTION_NAME)
        print("Deleted old collection")
    except Exception:
        pass

    collection = client.create_collection(name=COLLECTION_NAME)

    documents = [chunk["text"] for chunk in chunks]
    ids = [chunk["id"] for chunk in chunks]

    metadatas = [
        {
            "scheme": chunk["scheme"],
            "source_url": chunk["source_url"],
            "chunk_id": chunk["chunk_id"],
        }
        for chunk in chunks
    ]

    print("Creating embeddings...")

    embeddings = model.encode(
        documents,
        show_progress_bar=True,
    ).tolist()

    print("Adding documents to ChromaDB...")

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print("Vector database created successfully")


if __name__ == "__main__":
    main()