TXT_DIR = "bom_texts_clean"        # Folder with your .txt files
CHROMA_DIR = "chroma_db"           

CHUNK_SIZE = 1500
CHUNK_OVERLAP = 200
TOP_K = 4

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

URLS = [
    "https://bankofmaharashtra.bank.in/personal-banking/loans/home-loan",
    "https://bankofmaharashtra.bank.in/pradhan-mantri-awas-yojana-2",
    "https://bankofmaharashtra.bank.in/mahabank-vehicle-loan-scheme-for-two-wheelers-loans",
    "https://bankofmaharashtra.bank.in/topup-home-loan",
    "https://bankofmaharashtra.bank.in/gold-loan",
    "https://bankofmaharashtra.bank.in/maha-super-flexi-housing-loan-scheme",
    "https://bankofmaharashtra.bank.in/personal-banking/loans/car-loan",
    "https://bankofmaharashtra.bank.in/mahabank-vehicle-loan-scheme-for-second-hand-car",
    "https://bankofmaharashtra.bank.in/educational-loans",
    "https://bankofmaharashtra.bank.in/personal-banking/loans/personal-loan"
]


GEMINI_API_KEY = "" # Gemini API key


