import requests
import os

# Use the environment variable if it exists, otherwise default to the docker service name
url = os.getenv("OLLAMA_URL", "http://ollama:11434/api/tags")

try:
    print(f"Attempting to connect to Ollama at {url}...")
    response = requests.get(url, timeout=10)
    
    if response.status_code == 200:
        print("✅ SUCCESS: The API container can see Ollama!")
        models = [m['name'] for m in response.json().get('models', [])]
        print(f"Available Models: {models}")
        
        if "llama3.2:latest" in models or "llama3.2" in models:
            print("✨ Llama 3.2 is ready to go!")
        else:
            print("⚠️ Warning: Llama 3.2 not found. Run 'ollama pull llama3.2' in the ollama container.")
            
    else:
        print(f"❌ FAILED: Ollama responded with status {response.status_code}")
except Exception as e:
    print(f"❌ CONNECTION ERROR: {e}")
    print("\nTroubleshooting Tips:")
    print("1. Ensure the 'ollama' container is running (docker ps).")
    print("2. Check if the containers are on the same Docker network.")
    print("3. Verify the service name in docker-compose.yml matches 'ollama'.")