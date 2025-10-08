# MindCare RAG Chatbot - API Setup Guide

This guide explains how to run your MindCare RAG Chatbot with a FastAPI backend and Streamlit frontend.

## Architecture Overview

```
┌─────────────────┐    HTTP Requests    ┌─────────────────┐    Function Calls    ┌─────────────────┐
│   Streamlit     │ ──────────────────► │   FastAPI       │ ──────────────────► │     bot.py      │
│   Frontend      │                     │   Backend       │                     │   (RAG Logic)   │
│ (frontend_api.py)│ ◄────────────────── │  (backend.py)   │ ◄────────────────── │                 │
└─────────────────┘    JSON Responses   └─────────────────┘    LLM Responses    └─────────────────┘
```

## Quick Start

### Option 1: Run Both Servers Automatically
```bash
# Install dependencies (if not already done)
pip install -r requirements.txt

# Run both backend and frontend
python run_servers.py both
```

### Option 2: Run Servers Manually

#### Terminal 1 - Backend Server
```bash
# Start the FastAPI backend
python backend.py
```
The backend will start at: http://localhost:8000

#### Terminal 2 - Frontend Server
```bash
# Start the Streamlit frontend (API version)
streamlit run frontend_api.py
```
The frontend will start at: http://localhost:8501

## Available Endpoints

### FastAPI Backend (http://localhost:8000)

- **GET /** - Health check
- **POST /chat** - Main chat endpoint
  ```json
  {
    "message": "How can I manage anxiety?",
    "chat_history": []
  }
  ```
- **GET /health** - Backend status check

### API Documentation
Visit http://localhost:8000/docs for interactive API documentation (Swagger UI)

## File Structure

```
mindcare-rag-chatbot/
├── backend.py          # FastAPI server with RAG integration
├── frontend.py         # Original Streamlit app (direct import)
├── frontend_api.py     # New Streamlit app (HTTP requests)
├── bot.py             # RAG chatbot logic
├── run_servers.py     # Utility to run both servers
├── API_SETUP.md       # This guide
└── rag_pipeline/      # RAG components
    ├── retriever.py
    ├── chunking.py
    └── embed_and_store.py
```

## Usage Options

### 1. API Mode (Recommended for Production)
- **Frontend**: `frontend_api.py` - Makes HTTP requests to backend
- **Backend**: `backend.py` - FastAPI server
- **Benefits**: Scalable, can handle multiple clients, proper separation of concerns

### 2. Direct Mode (Good for Development)
- **Frontend**: `frontend.py` - Directly imports bot functions
- **Benefits**: Simpler setup, no network requests

## Features

### Backend Features
- ✅ RESTful API with FastAPI
- ✅ CORS enabled for frontend requests
- ✅ Automatic RAG chatbot initialization
- ✅ Error handling and status monitoring
- ✅ Pydantic models for request/response validation

### Frontend Features
- ✅ Real-time backend connection monitoring
- ✅ Beautiful chat interface
- ✅ Connection status indicators
- ✅ Error handling for network issues
- ✅ Chat history and statistics

## Troubleshooting

### Backend Issues
1. **Import errors**: Make sure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **RAG initialization fails**: Check if your Chroma database exists
   ```bash
   ls -la data/chroma_db/
   ```

3. **Port already in use**: Change the port in `backend.py`
   ```python
   uvicorn.run(app, host="0.0.0.0", port=8001)  # Change from 8000
   ```

### Frontend Issues
1. **Cannot connect to backend**: 
   - Make sure backend is running on http://localhost:8000
   - Check the `BACKEND_URL` in `frontend_api.py`

2. **Streamlit not found**: Install streamlit
   ```bash
   pip install streamlit
   ```

## Development

### Adding New Endpoints
Add new endpoints to `backend.py`:

```python
@app.post("/new-endpoint")
async def new_endpoint(request: YourRequestModel):
    # Your logic here
    return {"result": "success"}
```

### Modifying the Chat Logic
Edit the `generate_response` function in `bot.py` to customize the RAG behavior.

### Frontend Customization
Modify `frontend_api.py` to change the UI, add new features, or integrate with additional backend endpoints.

## Environment Variables

Create a `.env` file with:
```
hf_api_key=your_huggingface_api_key_here
```

## Production Deployment

For production deployment:

1. **Backend**: Deploy FastAPI with a production ASGI server
   ```bash
   pip install gunicorn
   gunicorn backend:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

2. **Frontend**: Deploy Streamlit with proper configuration
   ```bash
   streamlit run frontend_api.py --server.port 8501 --server.address 0.0.0.0
   ```

3. **Security**: 
   - Update CORS settings in `backend.py`
   - Use environment variables for sensitive data
   - Add authentication if needed

## Support

If you encounter issues:
1. Check the terminal output for error messages
2. Verify all dependencies are installed
3. Ensure your `.env` file contains the HuggingFace API key
4. Check that the Chroma database is properly initialized
