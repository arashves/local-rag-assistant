@echo off
SETLOCAL EnableDelayedExpansion

echo Setting Up RAG System ...
echo ---------------------------------

:: 1. Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker Desktop is not running. Please start it and try again.
    pause
    exit /b
)

:: 2. Spin up the containers
echo [1/4] Starting Docker containers...
:: We run in detached mode first to allow the follow-up 'exec' commands to work
docker-compose up -d --build

:: 3. Pull the Ollama Model
echo [2/4] Downloading Llama 3.2 model (this may take a few minutes)...
docker exec -it ollama ollama pull llama3.2

:: 4. Initialize Folders
echo [3/4] Preparing directory structure...
docker exec -it api_server python ./app/init_folders.py

:: 5. Success Message
echo [4/4] System is ready!
echo ---------------------------------
echo.
echo SUCCESS: System is running!
echo.
echo API:       http://localhost:8000/docs
echo QDRANT:    http://localhost:6333/dashboard
echo DASHBOARD: http://localhost:8501
echo.
echo ---------------------------------
echo [KEEP THIS WINDOW OPEN]
echo The system will shut down automatically when you close this window or press Ctrl+C.
echo.

:: Launch the browser automatically
start http://localhost:8501

:: 6. MONITORING MODE
:: Instead of 'exec streamlit', we just 'attach' to the logs.
:: This keeps the window open and shows you what the AI is doing in real-time.
docker-compose logs -f api_server

:: 7. CLEAN EXIT
echo.
echo Stopping services and cleaning up...
docker compose down
echo Done.
pause