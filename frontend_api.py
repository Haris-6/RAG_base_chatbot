import streamlit as st   #creates the web app interface
import requests  #connects frontend ↔ backend API
import time     #handles loading indicators
from datetime import datetime  #adds timestamps for chat messages

# Page configuration
st.set_page_config(
    page_title="Mental Health Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main {
        padding-top: 1rem;
    }
    
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        display: flex;
        align-items: flex-start;
    }
    
    .chat-message.user {
        background-color: #e3f2fd;
        margin-left: 2rem;
        color: #1565c0;
    }
    
    .chat-message.bot {
        background-color: #f5f5f5;
        margin-right: 2rem;
        color: #424242;
    }
    
    .chat-message .avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        margin-right: 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
    }
    
    .user .avatar {
        background-color: #2196f3;
        color: white;
    }
    
    .bot .avatar {
        background-color: #4caf50;
        color: white;
    }
    
    .chat-message .content {
        flex: 1;
    }
    
    .timestamp {
        font-size: 0.8rem;
        color: #666;
        margin-top: 0.5rem;
    }
    
    .stTextInput > div > div > input {
        border-radius: 20px;
    }
    
    .send-button {
        border-radius: 20px !important;
    }
    
    .connection-status {
        padding: 0.5rem;
        border-radius: 5px;
        margin-bottom: 1rem;
        text-align: center;
        font-weight: bold;
    }
    
    .connected {
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .disconnected {
        background-color: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

# Configuration
BACKEND_URL = "http://localhost:8000"

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hello! I'm your mental health assistant. How are you feeling today? I'm here to listen and provide support.",
        "timestamp": datetime.now().strftime("%H:%M")
    })

if "chat_input" not in st.session_state:
    st.session_state.chat_input = ""

if "backend_connected" not in st.session_state:
    st.session_state.backend_connected = False

def check_backend_connection():
    """Check if the FastAPI backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_chatbot_response_api(user_input: str, chat_history: list = None):
    """Get response from FastAPI backend"""
    try:
        payload = {
            "message": user_input,
            "chat_history": chat_history or []
        }
        
        response = requests.post(
            f"{BACKEND_URL}/chat",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()["response"]
        else:
            return f"Error: Backend returned status {response.status_code}"
            
    except requests.exceptions.ConnectionError:
        return "Error: Cannot connect to backend. Please make sure the FastAPI server is running on http://localhost:8000"
    except requests.exceptions.Timeout:
        return "Error: Request timed out. The backend might be processing your request."
    except Exception as e:
        return f"Error: {str(e)}"

def display_message(message, is_user=False):
    """Display a chat message with proper styling"""
    role_class = "user" if is_user else "bot"
    avatar_icon = "👤" if is_user else "🤖"
    
    st.markdown(f"""
    <div class="chat-message {role_class}">
        <div class="avatar">{avatar_icon}</div>
        <div class="content">
            <div>{message['content']}</div>
            <div class="timestamp">{message['timestamp']}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def clear_chat():
    """Clear the chat history"""
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hello! I'm your mental health assistant. How are you feeling today? I'm here to listen and provide support.",
        "timestamp": datetime.now().strftime("%H:%M")
    })

# Check backend connection
st.session_state.backend_connected = check_backend_connection()

# Sidebar
with st.sidebar:
    st.title("🧠 Mental Health Assistant")
    st.markdown("---")
    
    # Connection status
    st.subheader("Backend Status")
    if st.session_state.backend_connected:
        st.markdown('<div class="connection-status connected">✅ Connected to Backend</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="connection-status disconnected">❌ Backend Disconnected</div>', unsafe_allow_html=True)
        st.warning("Please start the FastAPI backend:\n```bash\npython backend.py\n```")
    
    if st.button("🔄 Check Connection", use_container_width=True):
        st.session_state.backend_connected = check_backend_connection()
        st.rerun()
    
    st.markdown("---")
    
    # Quick actions
    st.subheader("Quick Actions")
    if st.button("🆕 Clear Chat", use_container_width=True):
        clear_chat()
        st.rerun()
    

    
    # Settings
  
    show_timestamps = True  # Always show timestamps

# Main chat interface
st.title("💬 Chat with your Mental Health Assistant (API Mode)")

# Show connection warning if backend is not connected
if not st.session_state.backend_connected:
    st.error("⚠️ Backend is not connected. Please start the FastAPI server by running `python backend.py` in your terminal.")

# Chat container
chat_container = st.container()

with chat_container:
    # Display chat messages
    for message in st.session_state.messages:
        is_user = message["role"] == "user"
        if show_timestamps or "timestamp" not in message:
            display_message(message, is_user)
        else:
            temp_message = message.copy()
            temp_message["timestamp"] = ""
            display_message(temp_message, is_user)

# Chat input
st.markdown("---")
col1, col2 = st.columns([4, 1])

with col1:
    user_input = st.text_input(
        "Type your message here...",
        key="chat_input_field",
        placeholder="How are you feeling today?",
        label_visibility="collapsed",
        disabled=not st.session_state.backend_connected
    )

with col2:
    send_button = st.button(
        "Send 📤", 
        type="primary", 
        use_container_width=True,
        disabled=not st.session_state.backend_connected
    )

# Handle message sending
if send_button and user_input.strip() and st.session_state.backend_connected:
    # Add user message
    timestamp = datetime.now().strftime("%H:%M")
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": timestamp
    })
    
    # Show typing indicator
    with st.spinner("Assistant is typing..."):
        time.sleep(1.0)  # Fixed 1 second delay
        
        # Get bot response from API
        bot_response = get_chatbot_response_api(user_input, st.session_state.messages)
        
        # Add bot response
        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_response,
            "timestamp": datetime.now().strftime("%H:%M")
        })
    
    # Rerun to display new messages
    st.rerun()

# Handle Enter key submission
if user_input and not send_button:
    if st.session_state.backend_connected:
        st.info("💡 Press the Send button or click Enter to send your message")
    else:
        st.warning("⚠️ Please start the backend server first")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; font-size: 0.8rem;'>"
    "🤝 Remember: This is a supportive tool. For emergencies, please contact professional help immediately."
    "</div>",
    unsafe_allow_html=True
)
