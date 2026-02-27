from fastapi import FastAPI, BackgroundTasks
from langchain_qdrant import QdrantVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings
# Updated to the non-deprecated class
from langchain_ollama import OllamaLLM
from langchain_classic.chains import RetrievalQA

from qdrant_client import QdrantClient
from qdrant_client.http import models

from app.ingest import process_pdfs
import os

app = FastAPI(title="RAG System API")

# --- Configuration ---
QDRANT_URL = os.getenv("QDRANT_URL", "http://qdrant:6333")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
COLLECTION_NAME = "rag_data"

# 1. Initialize Embeddings (Must match ingest.py)
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

# 2. Initialize Qdrant Client & Ensure Collection
client = QdrantClient(url=QDRANT_URL)

if not client.collection_exists(COLLECTION_NAME):
    print(f"Creating collection: {COLLECTION_NAME}")
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
    )

# 3. Initialize the Vector Store connection
vectorstore = QdrantVectorStore(
    client=client,
    collection_name=COLLECTION_NAME,
    embedding=embeddings,
)

# 4. Initialize the LLM (Llama 3.2 via Ollama)
llm = OllamaLLM(
    model="llama3.2", 
    base_url=OLLAMA_URL
)

# --- API Endpoints ---

@app.get("/ask")
def ask_question(query: str):
    """
    Query the RAG system. 
    Searches Qdrant for context and uses Llama 3.2 to generate an answer.
    """
    # Setup the RAG Chain
    # We use 'k=3' to give the LLM the top 3 most relevant context chunks
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3})
    )
    
    response = qa_chain.invoke(query)
    # RetrievalQA returns a dict; 'result' is the LLM's text answer
    return {"question": query, "answer": response["result"]}

@app.post("/ingest")
async def start_ingestion(file_name: str, background_tasks: BackgroundTasks):
    """
    Trigger ingestion for a specific file in the /data folder.
    Runs as a background task to prevent API timeout.
    """
    file_path = f"./data/{file_name}"
    
    if not os.path.exists(file_path):
        return {"error": f"File {file_name} not found in data folder."}
    
    background_tasks.add_task(process_pdfs, file_path)
    
    return {"status": f"Ingestion of {file_name} started in the background."}

@app.get("/health")
def health_check():
    return {"status": "online", "model": "llama3.2", "vector_db": "qdrant"}