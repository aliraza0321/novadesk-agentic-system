"""Central settings for NovaDesk. Every other file imports from here."""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Windows only: some networks (university, antivirus) break HTTPS certificate
# checks. truststore makes Python use the Windows certificate store instead.
if sys.platform == "win32":
    try:
        import truststore
        truststore.inject_into_ssl()
    except ImportError:
        pass

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _get(name: str, default: str = "") -> str:
    """Read a setting: environment (.env) first, then Streamlit Secrets (cloud)."""
    value = os.getenv(name)
    if value:
        return value
    try:
        import streamlit as st
        return str(st.secrets.get(name, default))
    except Exception:
        return default


# ----- Secrets and model -----
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("GROQ_MODEL")

# ----- Demo protection -----
APP_PASSWORD = _get("APP_PASSWORD")                    # empty = no access code
MAX_USER_MESSAGES = int(_get("MAX_USER_MESSAGES", "25"))

# ----- RAG settings -----
DOCS_FOLDER = BASE_DIR / "data" / "docs"
VECTORSTORE_FOLDER = BASE_DIR / "vectorstore"
EMBED_MODEL = "BAAI/bge-small-en-v1.5"
CHUNK_SIZE = 600
CHUNK_OVERLAP = 100
TOP_K = 4