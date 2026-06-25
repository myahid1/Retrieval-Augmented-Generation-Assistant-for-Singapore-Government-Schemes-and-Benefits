from pathlib import Path
import json
import re
import pandas as pd


RAW_DIR = Path("data/raw_pages")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def slugify(name: str) -> str:
    name = name.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def chunk_text(text: str, chunk_size: int = 500, chunk_overlap: int = 100) -> list[str]:
    """
    Splits text into overlapping word chunks.

    Example:
    chunk_size = 500 means each chunk has around 500 words.
    chunk_overlap = 100 means the next chunk repeats the last 100 words.
    """

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]

        if len(chunk) >= 50:
            chunks.append(" ".join(chunk))

        start += chunk_size - chunk_overlap

    return chunks


def main():
    sources = pd.read_csv("data/sources.csv")
    all_chunks = []

    for _, row in sources.iterrows():
        scheme = row["scheme"]
        url = row["url"]
        slug = slugify(scheme)

        raw_file = RAW_DIR / f"{slug}.txt"

        if not raw_file.exists():
            print(f"Missing file: {raw_file}")
            continue

        text = raw_file.read_text(encoding="utf-8")
        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):
            record = {
                "id": f"{slug}_{i}",
                "scheme": scheme,
                "source_url": url,
                "chunk_id": i,
                "text": chunk,
            }

            all_chunks.append(record)

        print(f"{scheme}: {len(chunks)} chunks")

    output_path = PROCESSED_DIR / "chunks.json"

    output_path.write_text(
        json.dumps(all_chunks, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"\nSaved {len(all_chunks)} chunks to {output_path}")


if __name__ == "__main__":
    main()