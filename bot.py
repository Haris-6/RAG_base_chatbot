import os 
import dotenv
from huggingface_hub import InferenceClient
from rag_pipeline.retriever import get_retriever

# Load environment variables
dotenv.load_dotenv()
key = os.getenv("hf_api_key")

def create_rag_chatbot():
    """Create a RAG-enabled chatbot using the existing Chroma database."""
    
    # Initialize the retriever using your existing RAG pipeline
    retriever = get_retriever(top_k=3)
    
    # Initialize the HuggingFace client
    client = InferenceClient("Qwen/Qwen3-8B")
    
    return retriever, client

def generate_response(query: str, retriever, client):
    """Generate a response using RAG pipeline."""
    
    # Retrieve relevant documents
    relevant_docs = retriever.invoke(query)
    
    # Combine the retrieved context
    context = "\n\n".join([doc.page_content for doc in relevant_docs])
    
    # Create a prompt with context and query
    prompt = f"""Based on the following context, please answer the question accurately. and if the answer is not found in the context, please respond with "I don't know and Ask the Question related to Subject".:

Context:
{context}

Question: {query}

Answer:"""
    
    # Generate response using the LLM
    try:
        resp = client.chat_completion(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Error generating response: {str(e)}"

def main():
    """Main function to run the RAG chatbot."""
    
    print("RAG ChatBot initialized!")
    print("Using existing Chroma database with psychiatry data")
    print("Type 'quit' to exit\n")
    
    # Initialize the chatbot
    retriever, client = create_rag_chatbot()
    
    while True:
        # Get user input
        query = input("You: ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
            
        if not query:
            continue
            
        # Generate and display response
        print("Bot: ", end="")
        response = generate_response(query, retriever, client)
        print(response)
        print()

if __name__ == "__main__":
    main()
