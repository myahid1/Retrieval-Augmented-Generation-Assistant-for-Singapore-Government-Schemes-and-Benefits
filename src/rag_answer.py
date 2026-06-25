import os
from dotenv import load_dotenv
from openai import OpenAI

from src.retrieve import retrieve


load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

MODEL_NAME = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash")


def build_context(chunks: list[dict]) -> str:
    """
    Formats retrieved chunks into a source-labelled context block.
    """

    context_parts = []

    for i, chunk in enumerate(chunks, start=1):
        metadata = chunk["metadata"]

        source_block = f"""
[Source {i}]
Scheme: {metadata["scheme"]}
URL: {metadata["source_url"]}

Content:
{chunk["text"]}
"""
        context_parts.append(source_block)

    return "\n\n".join(context_parts)


def answer_question(question: str, top_k: int = 3) -> tuple[str, list[dict]]:
    """
    Retrieves relevant chunks, sends them to DeepSeek,
    and returns an answer plus the retrieved chunks.
    """

    chunks = retrieve(question, top_k=top_k)
    context = build_context(chunks)

    prompt = f"""
You are a Singapore government schemes assistant.

Your job is to answer the user's question using ONLY the retrieved official source context below.

Rules:
1. Do not use outside knowledge.
2. If the answer is not found in the context, say:
   "I could not find enough information in the provided official sources."
3. Cite your answer using [Source 1], [Source 2], etc.
4. Keep the answer clear and practical.

User question:
{question}

Retrieved context:
{context}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You answer questions using only the provided retrieved context.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0,
    )

    answer = response.choices[0].message.content

    return answer, chunks


if __name__ == "__main__":
    question = input("Ask a question: ")

    answer, chunks = answer_question(question)

    print("\nAnswer:")
    print(answer)

    print("\nSources retrieved:")
    for i, chunk in enumerate(chunks, start=1):
        print(
            f"[Source {i}] "
            f"{chunk['metadata']['scheme']} - "
            f"{chunk['metadata']['source_url']}"
        )