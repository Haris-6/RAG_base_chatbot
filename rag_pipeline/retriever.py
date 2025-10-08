from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Path to Chroma DB
CHROMA_DIR = "data/chroma_db"

def get_embeddings_model():
    """Initialize HuggingFace embeddings model (same one used for storage)."""
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    return HuggingFaceEmbeddings(model_name=model_name)

def load_vectorstore():
    """Load the existing Chroma vectorstore."""
    embeddings = get_embeddings_model()
    vectorstore = Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )
    return vectorstore

def get_retriever(top_k: int = 5):
    """Return a retriever to fetch top_k relevant docs."""
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
    return retriever

if __name__ == "__main__":
    retriever = get_retriever(top_k=3) # Fetch top 3 relevant documents and it is build in langchain function
    query = "What are Core Roles of Forensic Psychiatry?"
    results = retriever.get_relevant_documents(query)  #this returns a list of Document objects and it is build in langchain function

    print(f"🔎 Query: {query}\n")
    for i, doc in enumerate(results, start=1):
        print(f"--- Result {i} ---")
        print(doc.page_content[:300], "...")
        print("Metadata:", doc.metadata, "\n")
