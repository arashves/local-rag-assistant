# Local RAG Assistant 

A complete, containerized **Retrieval-Augmented Generation (RAG)** system that allows you to chat with your local PDF documents using **Llama 3.2** and **Qdrant**. No cloud APIs required—everything runs locally on your machine.

##  Features
* **Local LLM:** Powered by Ollama (Llama 3.2).
* **Vector Database:** High-performance similarity search using Qdrant.
* **Easy Ingestion:** Simply drop PDFs into the `/data` folder and sync via the dashboard.
* **One-Click Setup:** Automated Windows batch script handles container orchestration and model pulling.
* **Modern UI:** Streamlit-based chat interface with document status tracking.

##  Tech Stack
* **LLM:** Llama 3.2 (via Ollama)
* **Embeddings:** BGE-Small-EN-v1.5 (HuggingFace)
* **Orchestration:** LangChain
* **API:** FastAPI
* **Frontend:** Streamlit
* **Infrastructure:** Docker Compose

## 📂 Project Structure
```text
├── app/
│   ├── main.py              # FastAPI Backend & RAG Chain logic
│   ├── gui.py               # Streamlit Frontend UI
│   ├── ingest.py            # PDF Parsing & Vector Ingestion
│   ├── init_folders.py      # Directory & Volume Initialization
│   └── test_connection.py   # Connectivity Diagnostic Tool
├── data/                    # PDF Storage (Host Volume)
├── ollama_data/             # Persisted LLM weights (Host Volume)
├── qdrant_data/             # Persisted Vector Indexes (Host Volume)
├── docker-compose.yml       # Multi-container orchestration
├── Dockerfile               # Multi-service build configuration
├── requirements.txt         # Python dependencies
├── setup.bat                # Automated First-Time Setup
├── run.bat                  # Daily Execution Script
└── LICENSE.txt              # License information
```
##  Quick Start (Windows)

### Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

### Installation
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/arashves/local-rag-assistant.git](https://github.com/arashves/local-rag-assistant.git)
   cd your-repo-name
2. **Setup the system and initilize docker container:**
    ```bash
   ./setup.bat 
   ```
   or
   double click on the setup.bat

3. **Daily Usage:**
   Once the initial setup is finished, use the optimized run script for instant startup:
   ```Bash
   ./run.bat
   ```
   or
   double click on the run.bat

4. **Proper Shutdown:**
   In case docker containers keep running, you can shut them down running the following command:
   ```Bash
   docker compose down
   ```
