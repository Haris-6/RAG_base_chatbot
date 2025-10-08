import json
from langchain.schema import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Paths
PROCESSED_PATH = "data/processed/all_chunks.json"
CHROMA_DIR = "data/chroma_db"

def load_chunks():
    """Load chunked text from JSON"""
    with open(PROCESSED_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def create_documents():
    """Convert chunks into LangChain Documents"""
    chunks = load_chunks()
    documents = [
        Document(page_content=chunk["content"], metadata=chunk["metadata"])
        for chunk in chunks
    ]
    return documents

def get_embeddings_model():
    """Initialize HuggingFace embeddings model"""
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    return HuggingFaceEmbeddings(model_name=model_name)

def embed_and_store():
    """Create embeddings and store them in Chroma"""
    docs = create_documents()
    print(f"✅ Loaded {len(docs)} documents for embeddings")

    embeddings = get_embeddings_model()

    # Create or load persistent Chroma DB
    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=CHROMA_DIR
    )

    # Save DB
    vectorstore.persist()
    print(f"✅ Stored {len(docs)} documents in Chroma at {CHROMA_DIR}")

if __name__ == "__main__":
    embed_and_store()
