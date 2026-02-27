import streamlit as st
import requests
import os
from qdrant_client import QdrantClient

# Configuration
# 'api_server' is the service name in your docker-compose
API_URL = "http://api_server:8000/ask"
QDRANT_URL = "http://qdrant:6333"
DATA_DIR = "./data"
COLLECTION_NAME = "rag_data"

st.set_page_config(page_title="Local RAG Assistant", layout="wide")

# --- 1. Sidebar: Document Management ---
with st.sidebar:
    st.title("📂 Document Manager")
    
    # Get files from local directory
    local_files = [f for f in os.listdir(DATA_DIR) if f.endswith('.pdf')]
    
    # Get unique filenames from Qdrant
    try:
        client = QdrantClient(url=QDRANT_URL)
        # We scroll through points to find unique source filenames in metadata
        results = client.scroll(collection_name=COLLECTION_NAME, limit=100, with_payload=True)[0]
        ingested_files = set(r.payload.get("source") for r in results if r.payload)
    except Exception:
        ingested_files = set()
        st.error("Could not connect to Qdrant.")

    st.subheader("Sync Status")
    to_process = []
    for file in local_files:
        is_ingested = file in ingested_files
        icon = "✅" if is_ingested else "⏳"
        label = f"{icon} {file}"
        
        if not is_ingested:
            if st.checkbox(label, key=file):
                to_process.append(file)
        else:
            st.write(label)

    if st.button("Process Selected Files"):
        if to_process:
            with st.spinner(f"Ingesting {len(to_process)} files..."):
                # Here we call your existing ingest logic
                # For now, we simulate the call to your python script
                os.system(f"python ./app/ingest.py") 
                st.success("Ingestion complete!")
                st.rerun()
        else:
            st.info("No new files selected.")

# --- 2. Main UI: Chat Interface ---
st.title("RAG Chat")
st.markdown("Ask questions about your uploaded documents.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("What is ...?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Llama 3.2 is thinking..."):
            try:
                response = requests.get(f"{API_URL}?query={prompt}")
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer found.")
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error("API Error: Check if api_server is running.")
            except Exception as e:
                st.error(f"Connection failed: {e}")