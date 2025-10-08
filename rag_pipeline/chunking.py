# rag_pipeline/chunking.py

import os
import json
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import PyPDFLoader
from typing import List


def load_pdf_documents(data_path: str) -> List:
    """Load all .pdf files from a directory."""
    pdf_docs = []
    for file in os.listdir(data_path):  
        if file.endswith(".pdf"):  # Only process PDF files
            loader = PyPDFLoader(os.path.join(data_path, file)) # Load PDF
            pdf_docs.extend(loader.load())
    print(f"✅ Loaded {len(pdf_docs)} PDF pages from {data_path}")
    return pdf_docs


def chunk_documents(documents: List, chunk_size: int = 500, chunk_overlap: int = 50) -> List:
    """
    Split documents into smaller chunks for embeddings.
    
    Args:
        documents (List): List of documents from LangChain loader
        chunk_size (int): Maximum size of each chunk
        chunk_overlap (int): Overlap between chunks to preserve context
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✅ Split into {len(chunks)} chunks")
    return chunks


def save_chunks(chunks: List, output_dir: str = "data/processed"):
    """Save all chunks with metadata into a JSON file."""
    os.makedirs(output_dir, exist_ok=True)

    chunks_data = []
    for i, chunk in enumerate(chunks):
        chunks_data.append({
            "id": i + 1,
            "content": chunk.page_content,
            "metadata": chunk.metadata
        })

    output_file = os.path.join(output_dir, "all_chunks.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(chunks_data, f, indent=4, ensure_ascii=False)

    print(f"✅ Saved {len(chunks)} chunks with metadata into {output_file}")


if __name__ == "__main__":
    # Load both text and PDF documents
    pdf_docs = load_pdf_documents("data/raw")
    all_docs = pdf_docs

    # Chunk them
    chunks = chunk_documents(all_docs)

        # Save preview
    os.makedirs("data/processed", exist_ok=True)
    with open("data/processed/chunks_preview.txt", "w", encoding="utf-8") as f:
        for i, chunk in enumerate(chunks[:5]):
            f.write(f"--- Chunk {i+1} ---\n")
            f.write(chunk.page_content + "\n\n")
            
    # Save all chunks with metadata
    save_chunks(chunks)
