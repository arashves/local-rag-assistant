from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http import models
import os

def process_pdfs(target_path: str):
    # 1. Setup Configuration
    collection_name = "rag_data"
    url = os.getenv("QDRANT_URL", "http://qdrant:6333")
    
    # Initialize Embeddings (BGE-Small is fast and runs great on CPU)
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    
    # Initialize Qdrant Client
    client = QdrantClient(url=url)

    # 2. Ensure Collection Exists (First-run safety)
    if not client.collection_exists(collection_name):
        print(f"Creating collection: {collection_name}")
        client.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
        )

    # Initialize the Vector Store
    vectorstore = QdrantVectorStore(
        client=client,
        collection_name=collection_name,
        embedding=embeddings,
    )

    # 3. Identify files to process
    files_to_load = []
    if os.path.isdir(target_path):
        files_to_load = [os.path.join(target_path, f) for f in os.listdir(target_path) if f.endswith('.pdf')]
    else:
        files_to_load = [target_path]

    if not files_to_load:
        return "No PDF files found to process."

    # 4. Load, Split, and Add
    for file in files_to_load:
        print(f"Processing: {os.path.basename(file)}")
        loader = PyPDFLoader(file)
        docs = loader.load()
        
        # Split text into manageable chunks for the LLM context window
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        splits = text_splitter.split_documents(docs)
        
        # Clean metadata source to filename only for the UI's "Sync Status" logic
        for split in splits:
            split.metadata["source"] = os.path.basename(file)
            
        vectorstore.add_documents(splits)
    
    return f"Success! Processed {len(files_to_load)} files."

if __name__ == "__main__":
    # Standard entry point for the 'Process' button in gui.py
    # We default to the mapped volume path
    print(process_pdfs("./data"))