# Singapore Government Schemes RAG Assistant

A Retrieval-Augmented Generation (RAG) assistant that answers questions about Singapore government schemes using retrieved official sources and cited context.

## App Demo

### Home Page

![App Home Page](outputs/screenshots/app_homepage.PNG)

### Example Answer with Citations

![Example Answer](outputs/screenshots/example_answer.PNG)

### Retrieved Sources

![Retrieved Sources](outputs/screenshots/retrieved_sources.PNG)

## Project Overview

This project builds a Retrieval-Augmented Generation (RAG) assistant for Singapore government schemes and benefits. The assistant retrieves relevant information from official public sources and uses a large language model to generate grounded answers with citations.

The goal of this project is to explore how RAG can reduce hallucination by forcing the model to answer based on retrieved source documents instead of relying only on model memory.

## Problem Statement

Information about Singapore government schemes is spread across multiple official websites. Users may need to search through different pages to understand eligibility, benefits, application steps, and scheme details.

This project aims to create a simple assistant that can answer user questions by retrieving relevant official information and generating a clear response based on the retrieved content.



## Dataset / Sources

The knowledge base was built using public information from official Singapore government-related sources, including pages on:

* Baby Bonus Scheme
* Large Families Scheme
* ComCare
* GST Voucher
* Assurance Package

The source URLs are stored in `data/sources.csv`.

## Methodology

The project follows a standard RAG workflow:

1. Collect official source URLs.
2. Scrape webpage text.
3. Clean the extracted text.
4. Split long documents into smaller chunks.
5. Generate embeddings for each chunk.
6. Store embeddings in a vector database.
7. Retrieve the most relevant chunks for a user query.
8. Use an LLM to generate an answer based only on the retrieved context.

## RAG Pipeline

```text
Official government webpages
        ↓
Text scraping and cleaning
        ↓
Chunking
        ↓
Embedding generation
        ↓
Vector database storage
        ↓
User question
        ↓
Semantic retrieval
        ↓
LLM-generated answer with citations
```

## Requirements

* Python
* BeautifulSoup
* Pandas
* SentenceTransformers
* ChromaDB
* DeepSeek API
* Streamlit
* dotenv

## Example Questions

The assistant can answer questions such as:

* What is the Baby Bonus Scheme?
* Who is eligible for ComCare?
* What support is available for large families?
* What is the GST Voucher?
* What is the Assurance Package?

## Evaluation

The system was evaluated using a small set of test questions. For each question, I checked whether:

* The correct scheme was retrieved.
* The generated answer was grounded in the retrieved sources.
* The answer included citations.
* The model avoided answering when the retrieved sources were insufficient.

Evaluation results are stored in:

```text
evaluation/evaluation_results.csv
```

## Limitations

Some government websites are JavaScript-rendered, meaning simple scraping with `requests` and `BeautifulSoup` may not capture the full page content. For example, some pages may only return a message such as “You need to enable JavaScript to run this app.”

The current system also uses a small number of sources, so it may not answer questions outside the included schemes.

## Future Improvements

Future improvements could include:

* Adding more Singapore government schemes and benefits.
* Using a JavaScript-capable scraper such as Playwright or Selenium.
* Improving chunking strategy.
* Adding reranking for better retrieval accuracy.
* Expanding the evaluation set.
* Deploying the Streamlit app online.
* Adding a clearer citation display in the user interface.

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Create a `.env` file with the API key (Replacable with any model and valid API key):

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Run the python codes in order:

```bash
python -m src.scrape_pages
python -m src.chunk_text
python -m src.build_vector_db
```

Test retrieval:

```bash
python -m src.retrieve
```

Test the RAG answer generation:

```bash
python -m src.rag_answer
```

Run the Streamlit app:

```bash
python -m streamlit run app.py
```

## Project Structure

```text
project/
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── sources.csv
│   ├── raw_pages/
│   ├── processed/
│   └── chroma_db/
├── src/
│   ├── clean_text.py
│   ├── scrape_pages.py
│   ├── chunk_text.py
│   ├── build_vector_db.py
│   ├── retrieve.py
│   └── rag_answer.py
├── evaluation/
│   └── evaluation_results.csv
└── outputs/
    └── screenshots/
```
