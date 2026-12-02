import os
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

CHROMA_DIR = os.getenv("CHROMA_DB_DIR", "chroma_db")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
COLLECTION_NAME = "meeting_transcript"

_embeddings = None


def get_embeddings() -> HuggingFaceEmbeddings:
    """Lazily initialize and cache the HuggingFace embedding model."""
    global _embeddings
    if _embeddings is None:
        _embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return _embeddings


def build_vector_store(transcript: str, persist_directory: str = CHROMA_DIR) -> Chroma:
    """Split a transcript into chunks and index them into a fresh Chroma collection."""
    if not transcript or not transcript.strip():
        raise ValueError("Cannot build vector store from an empty transcript.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    chunks = splitter.split_text(transcript)

    client = chromadb.PersistentClient(path=persist_directory)
    existing = [c.name for c in client.list_collections()]
    if COLLECTION_NAME in existing:
        client.delete_collection(name=COLLECTION_NAME)

    return Chroma.from_texts(
        texts=chunks,
        embedding=get_embeddings(),
        client=client,
        collection_name=COLLECTION_NAME,
    )


def load_vector_store(persist_directory: str = CHROMA_DIR) -> Chroma:
    """Load an existing persisted Chroma vector store."""
    client = chromadb.PersistentClient(path=persist_directory)
    return Chroma(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
    )


def get_retriever(vector_store: Chroma, k: int = 4):
    """Create a similarity retriever over the given vector store."""
    return vector_store.as_retriever(search_kwargs={"k": k})
