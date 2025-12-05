import os, re, logging
from sentence_transformers import SentenceTransformer
import chromadb
from google import genai
from google.genai import types
import config

# ----------------- LOGGING SETUP -----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("embeddings.log"),
        logging.StreamHandler()
    ]
)

# ----------------- HELPER FUNCTIONS -----------------
def clean_text(text):
    return re.sub(r'\s+', ' ', text).strip()

def chunk_text(text, chunk_size=config.CHUNK_SIZE, overlap=config.CHUNK_OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

# ----------------- INITIALIZE LLM CLIENT -----------------
llm_client = genai.Client(api_key=config.GEMINI_API_KEY)

# ----------------- LOAD TXT FILES -----------------
all_chunks, metadata_list = [], []
txt_files = [f for f in os.listdir(config.TXT_DIR) if f.endswith(".txt")]
logging.info(f"[+] Found {len(txt_files)} text files.")

for file_name in txt_files:
    file_path = os.path.join(config.TXT_DIR, file_name)
    with open(file_path, "r", encoding="utf-8") as f:
        text = clean_text(f.read())
        chunks = chunk_text(text)
        all_chunks.extend(chunks)
        metadata_list.extend([{"source_file": file_name}] * len(chunks))

logging.info(f"[+] Total chunks to embed: {len(all_chunks)}")

# ----------------- CREATE EMBEDDINGS -----------------
logging.info("[+] Loading embedding model...")
model = SentenceTransformer(config.EMBEDDING_MODEL)
logging.info("[+] Creating embeddings...")
embeddings = model.encode(all_chunks, show_progress_bar=True)
logging.info("[✓] Embeddings created.")

# ----------------- INITIALIZE CHROMA DB -----------------
logging.info("[+] Initializing Chroma DB...")
chroma_client = chromadb.PersistentClient(path=config.CHROMA_DIR)
collection = chroma_client.get_or_create_collection(
    name="bom_loans",
    metadata={"description": "Bank of Maharashtra Loan Chunks"}
)

# ----------------- ADD TO COLLECTION -----------------
logging.info("[+] Adding embeddings to Chroma DB...")
ids = [f"chunk_{i}" for i in range(len(all_chunks))]
collection.add(
    ids=ids,
    embeddings=embeddings.tolist(),
    documents=all_chunks,
    metadatas=metadata_list
)
logging.info(f"[✓] Vector store ready with {len(all_chunks)} chunks!")

# ----------------- QUERY FUNCTION -----------------
def query_with_llm(question, top_k=config.TOP_K):
    logging.info(f"\n[+] Retrieving relevant chunks for: '{question}'")
    query_emb = model.encode([question]).tolist()
    results = collection.query(query_embeddings=query_emb, n_results=top_k)

    retrieved_texts = [results['documents'][0][i] for i in range(len(results['documents'][0]))]
    
    context = "\n\n".join(retrieved_texts)
    prompt = f"Answer the question based on the following context:\n{context}\n\nQuestion: {question}\nAnswer:"

    response = llm_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[types.Content(parts=[types.Part(text=prompt)])]
    )
    logging.info("\n[✓] LLM Response:\n" + response.text)
    return response.text

# ----------------- MAIN -----------------
if __name__ == "__main__":
    while True:
        q = input("\nEnter your question (or 'exit' to quit): ")
        if q.lower() == "exit":
            break
        query_with_llm(q)

