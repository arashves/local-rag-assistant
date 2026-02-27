FROM python:3.12-slim

WORKDIR /app

# Install system dependencies for PDF processing if needed
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy and install requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the code
COPY . .

# Expose ports for FastAPI (8000) and Streamlit (8501)
EXPOSE 8000 8501

# Updated CMD for better signal handling
CMD uvicorn app.main:app --host 0.0.0.0 --port 8000 & streamlit run app/gui.py --server.address 0.0.0.0 --server.port 8501