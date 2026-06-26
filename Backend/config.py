from dotenv import load_dotenv
import os

load_dotenv()

# =========================
# DATABASE
# =========================

DATABASE_URL = os.getenv("DATABASE_URL")

# =========================
# JWT
# =========================

JWT_SECRET = os.getenv("JWT_SECRET")

JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
)

# =========================
# FILE STORAGE
# =========================

UPLOAD_DIR = os.getenv(
    "UPLOAD_DIR",
    "uploads"
)

# =========================
# SUPABASE
# =========================

SUPABASE_URL = os.getenv(
    "SUPABASE_URL"
)

SUPABASE_KEY = os.getenv(
    "SUPABASE_KEY"
)

# =========================
# OLLAMA
# =========================

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:3b"
)

# =========================
# EMBEDDING MODEL
# =========================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "BAAI/bge-small-en-v1.5"
)