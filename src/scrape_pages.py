from pathlib import Path
import re
import pandas as pd
import requests

from src.clean_text import html_to_text


RAW_DIR = Path("data/raw_pages")
RAW_DIR.mkdir(parents=True, exist_ok=True)


def slugify(name: str) -> str:
    """
    Converts scheme names into safe filenames.
    Example: 'Baby Bonus' -> 'baby_bonus'
    """
    name = name.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def scrape_page(url: str) -> str:
    """
    Downloads one webpage and returns cleaned text.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; SG-Gov-RAG-Portfolio-Project/1.0)"
    }

    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    return html_to_text(response.text)


def main():
    sources = pd.read_csv("data/sources.csv")

    for _, row in sources.iterrows():
        scheme = row["scheme"]
        url = row["url"]

        print(f"Scraping: {scheme}")

        try:
            text = scrape_page(url)

            filename = slugify(scheme) + ".txt"
            output_path = RAW_DIR / filename

            output_path.write_text(text, encoding="utf-8")

            print(f"Saved to {output_path}")

        except Exception as e:
            print(f"Failed to scrape {scheme}: {e}")


if __name__ == "__main__":
    main()