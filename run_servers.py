#!/usr/bin/env python3
"""
Utility script to help run the MindCare RAG Chatbot servers
"""

import subprocess   #Runs external commands/programs (like python backend.py) from Python
import sys
import time
import threading


def run_backend():
    """Run the FastAPI backend server"""
    print("🚀 Starting FastAPI backend server...")
    try:
        subprocess.run([sys.executable, "backend.py"], check=True)
    except KeyboardInterrupt:
        print("\n⏹️ Backend server stopped")
    except Exception as e:
        print(f"❌ Error running backend: {e}")

def run_frontend():
    """Run the Streamlit frontend"""
    print("🚀 Starting Streamlit frontend...")
    try:
        # Wait a bit for backend to start
        time.sleep(3)
        subprocess.run(["streamlit", "run", "frontend_api.py"], check=True)
    except KeyboardInterrupt:
        print("\n⏹️ Frontend server stopped")
    except Exception as e:
        print(f"❌ Error running frontend: {e}")

def main():
    print("🧠 MindCare RAG Chatbot - Server Launcher")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        if mode == "backend":
            run_backend()
        elif mode == "frontend":
            run_frontend()
        elif mode == "both":
            # Run both servers in separate threads
            backend_thread = threading.Thread(target=run_backend, daemon=True)
            frontend_thread = threading.Thread(target=run_frontend, daemon=True)
            
            backend_thread.start()
            frontend_thread.start()
            
            try:
                # Keep main thread alive
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\n⏹️ Shutting down servers...")
                sys.exit(0)
        else:
            print("❌ Invalid mode. Use: backend, frontend, or both")
            sys.exit(1)
    else:
        print("Usage:")
        print("  python run_servers.py backend    # Run only FastAPI backend (port 8000)")
        print("  python run_servers.py frontend   # Run only Streamlit frontend")
        print("  python run_servers.py both       # Run both servers")
        print("\nManual commands:")
        print("  Backend:  python backend.py      # Runs on http://localhost:8000")
        print("  Frontend: streamlit run frontend_api.py  # Runs on http://localhost:8501")

if __name__ == "__main__":
    main()
