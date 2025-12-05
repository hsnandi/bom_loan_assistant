# Bank of Maharashtra: Loan Product Assistant

## Project Overview

This project is a small proof-of-concept tool I built called Loan Product Assistant. Its goal is to help answer questions about Bank of Maharashtra’s loan products, like interest rates, loan tenures, and special schemes.

The assistant works by first collecting loan information from the bank’s official website, organizing it, and then using a RAG (Retrieval-Augmented Generation) pipeline to provide accurate answers via a Gemini LLM.

## How to Set Up

### Requirements

1. Python 3.9+

2. Chrome browser

3. Google ChromeDriver (the project handles this automatically)

### Install Dependencies


```bash
pip install -r requirements.txt
```

Dependencies include:

- selenium 
- webdriver-manager 
- beautifulsoup4 
- sentence-transformers 
- chromadb 
- google-genai 
- tqdm



## How to Use

1. Scrape Loan Pages

```bash
python scrape.py
```

This collects loan information from the official Bank of Maharashtra website and saves it in bom_texts_clean folder.

2. Generate Embeddings & Run RAG Pipeline

```bash
python embeddings.py
```

- The script reads the cleaned text files.
- Breaks them into chunks for better retrieval.
- Generates embeddings for each chunk and stores them in ChromaDB.
- Opens a simple CLI where you can ask questions about loans.

Example:

```bash
Enter your question (or 'exit' to quit): What is the interest rate for a home loan?
```

The assistant will return a detailed answer generated using the LLM.

## My Choices & Reasoning

### Libraries: 

- Selenium + WebDriver Manager: To handle dynamic pages with accordions and tabs.
- BeautifulSoup: For cleaning the HTML and extracting relevant text.
- SentenceTransformers: For converting text chunks into embeddings.
- ChromaDB: A lightweight vector database to store embeddings.
- Google Gemini (genai): LLM for generating answers from retrieved chunks.

### Data Strategy:

- Scraped text is cleaned and stored in separate .txt files.
- Text is split into overlapping chunks (1500 characters, 200 overlap) to preserve context for better retrieval.

### Model Selection:

- Embedding Model: all-MiniLM-L6-v2 — lightweight, fast, and effective. I chose this model because it is lightweight, fast, and provides good semantic similarity for short to medium-length text chunks. It’s ideal for this POC since the knowledge base is relatively small, and we need quick embedding generation without heavy computation.
I avoided larger models like all-mpnet-base-v2 or OpenAI embeddings because they are more resource-intensive and slower, which would be overkill for this scale of the project.
- LLM: Gemini 2.5 Flash — Gemini 2.5 Flash was selected for its ability to generate precise answers from the retrieved context. It integrates well with the RAG approach and is accessible via API.
I did not use local LLMs like LLaMA or Mistral because setting them up for inference requires GPU resources and more configuration, which wasn’t necessary for this POC. Using Gemini ensures reliable and consistent answers while keeping the project setup simple.

- Vector database : ChromaDB — I used ChromaDB because it is lightweight, easy to integrate with Python, and works well for small to medium-scale embeddings. For this POC, it allows storing embeddings persistently without needing a full-fledged, complex vector database setup.I didn’t use FAISS or Pinecone because they either require additional setup (FAISS needs compilation or GPU for large datasets) or an account/external API (Pinecone). ChromaDB keeps the system self-contained, simple, and fast enough for this project. ChromaDB strikes the right balance for a POC minimal setup, persistence support, and reliable retrieval of relevant chunks for the RAG pipeline.

### Challenges:

- Some pages had dynamic content and accordions that needed to be clicked programmatically.
- HTML pages contained menus, headers, and scripts which had to be removed for clean text.
- Chunking text for embeddings was tricky — needed to balance context retention and retrieval accuracy.

### What I Could Improve: 

- Cache embeddings so they don’t need to be regenerated every time, improving efficiency for repeated queries.
- Scrape additional loan-related pages like circulars or announcements to make the knowledge base more comprehensive.
- Web interface via FastAPI or Django: Currently, the system runs in a console. A web interface would allow users to interact with the Loan Product Assistant through a browser, providing structured input/output and making it easier to scale for multiple users.
- Enhance query handling and context: For the POC, the system uses simple top-k retrieval. This could be extended with more advanced ranking or summarization to improve answer accuracy for very detailed questions.
- Periodic updates to the knowledge base: The POC uses static text files. Automating updates from official sources could ensure answers always reflect the latest loan offerings and policies.

## Summary 

1. Run scrape.py → collect loan info

2. Run embeddings.py → create embeddings and ask questions

3. The assistant can answer queries like interest rates, loan tenures, special schemes, and concessions for women or defense personnel.

## Video Walkthrough

URL : https://drive.google.com/file/d/1jr9m2Pfs7APNmI1wwyFrxWp31ohQXolS/view 