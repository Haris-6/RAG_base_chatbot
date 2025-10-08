# RAG ChatBot Setup Guide

## 🎉 Your RAG ChatBot is Fixed and Ready!

### What was fixed:
1. ✅ **Dependencies**: Fixed missing langchain packages and merge conflicts in requirements.txt
2. ✅ **Code Issues**: Removed debugging code and fixed incorrect similarity_search usage
3. ✅ **RAG Integration**: Properly integrated with your existing Chroma database
4. ✅ **Unicode Issues**: Fixed display problems on Windows

### How to use your RAG ChatBot:

#### 1. Set up HuggingFace API Key (Required)
Create a `.env` file in your project root with:
```
hf_api_key=your_actual_huggingface_token_here
```

Get your free token from: https://huggingface.co/settings/tokens

#### 2. Run the ChatBot
```bash
# Activate your virtual environment (if not already active)
.\assistantenv\Scripts\Activate.ps1

# Run the chatbot
python bot.py
```

#### 3. Test the System (Optional)
```bash
# Run the test script to verify everything works
python test_rag.py
```

### Features:
- 🧠 **RAG-Powered**: Uses your existing psychiatry knowledge base
- 💬 **Interactive Chat**: Type questions and get AI responses
- 🔍 **Context-Aware**: Retrieves relevant documents before answering
- 🚀 **HuggingFace Integration**: Uses Qwen/Qwen3-8B model

### Example Usage:
```
You: What are the core roles of forensic psychiatry?
Bot: Based on the context from your documents, forensic psychiatry involves...

You: Tell me about mental health assessments
Bot: According to the retrieved information...

You: quit
Goodbye!
```

### Files Overview:
- `bot.py` - Main interactive chatbot (FIXED)
- `test_rag.py` - Test script to verify functionality
- `rag_pipeline/` - Your existing RAG components
- `data/chroma_db/` - Your vector database with psychiatry data

### Troubleshooting:
- If you get Unicode errors, make sure you're using the fixed bot.py
- If retrieval fails, check that your Chroma database exists in `data/chroma_db/`
- If HuggingFace fails, verify your API key in the `.env` file
