from fastapi import FastAPI, HTTPException #fastapi is lightweight, high-performance Python web framework for building APIs. and HTTPException is used to handle errors and return appropriate HTTP status codes.  
from fastapi.middleware.cors import CORSMiddleware #it is used to handle Cross-Origin Resource Sharing (CORS) which allows your frontend (Streamlit app) to communicate with this backend API.
from pydantic import BaseModel  #it used to define request and response data structures.
from typing import List, Dict, Any #it is used for type hinting to improve code readability and maintainability.
import uvicorn #it is used to run the FastAPI application.
from bot import create_rag_chatbot, generate_response

# Initialize FastAPI app
app = FastAPI(title="MindCare RAG Chatbot API", version="1.0.0")

# Add CORS middleware to allow requests from Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your Streamlit URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class ChatMessage(BaseModel):
    role: str
    content: str
    timestamp: str = None

class ChatRequest(BaseModel):
    message: str
    chat_history: List[ChatMessage] = []

class ChatResponse(BaseModel):
    response: str
    status: str = "success"

# Global variables to store the chatbot components
retriever = None
client = None

@app.on_event("startup")
async def startup_event():
    """Initialize the RAG chatbot when the server starts"""
    global retriever, client
    try:
        retriever, client = create_rag_chatbot()
        print("RAG Chatbot initialized successfully!")
    except Exception as e:
        print(f"Error initializing chatbot: {e}")
        raise e

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "MindCare RAG Chatbot API is running!"}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main chat endpoint that receives a message and returns a response
    """
    global retriever, client
    
    if retriever is None or client is None:
        raise HTTPException(status_code=500, detail="Chatbot not initialized")
    
    try:
        # Generate response using the bot.py functions
        response = generate_response(request.message, retriever, client)
        
        return ChatResponse(
            response=response,
            status="success"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    global retriever, client
    
    status = "healthy" if (retriever is not None and client is not None) else "unhealthy"
    
    return {
        "status": status,
        "chatbot_initialized": retriever is not None and client is not None
    }

# Function to be imported by the Streamlit frontend
def get_chatbot_response(user_input: str, chat_history: List[Dict[str, Any]] = None) -> str:
    """
    Function that can be imported by frontend.py to get chatbot responses
    This maintains compatibility with your existing frontend code
    """
    global retriever, client
    
    # Initialize if not already done
    if retriever is None or client is None:
        retriever, client = create_rag_chatbot()
    
    try:
        response = generate_response(user_input, retriever, client)
        return response
    except Exception as e:
        return f"Error generating response: {str(e)}"

if __name__ == "__main__":
    # Run the FastAPI server
    uvicorn.run(app, host="0.0.0.0", port=8000)
