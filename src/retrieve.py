import chromadb
from sentence_transformers import SentenceTransformer


CHROMA_PATH = "data/chroma_db"
COLLECTION_NAME = "sg_gov_schemes"


model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_collection(name=COLLECTION_NAME)


def retrieve(question: str, top_k: int = 3) -> list[dict]:
    """
    Retrieves the most relevant chunks for a user question.
    """

    question_embedding = model.encode([question]).tolist()[0]

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
    )

    retrieved_chunks = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    for doc, metadata, distance in zip(documents, metadatas, distances):
        retrieved_chunks.append(
            {
                "text": doc,
                "metadata": metadata,
                "distance": distance,
            }
        )

    return retrieved_chunks


if __name__ == "__main__":
    question = input("Ask a question: ")

    chunks = retrieve(question)

    for i, chunk in enumerate(chunks, start=1):
        print("\n" + "=" * 80)
        print(f"Result {i}")
        print(f"Scheme: {chunk['metadata']['scheme']}")
        print(f"Source: {chunk['metadata']['source_url']}")
        print(f"Distance: {chunk['distance']}")
        print("-" * 80)
        print(chunk["text"][:1000])