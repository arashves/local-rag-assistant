import os

def create_dirs():
    # These paths are relative to the root inside the container
    folders = ['./data', './qdrant_data', './ollama_data']
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Verified directory: {folder}")

if __name__ == "__main__":
    create_dirs()