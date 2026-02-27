@echo off
SETLOCAL EnableDelayedExpansion

echo Launching RAG System ...
echo ---------------------------------

:: 1. Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker Desktop is not running. Please start it and try again.
    pause
    exit /b
)

:: 2. Start existing containers (fast)
echo [1/2] Waking up services...
docker-compose up -d

:: 3. Launch the Dashboard
echo [2/2] Starting the User Interface...
echo ---------------------------------
echo.
echo SUCCESS: System is online!
echo.
echo DASHBOARD: http://localhost:8501
echo API:       http://localhost:8000/docs
echo.
echo ---------------------------------
echo Keep this window open while using the app.
echo To shut down: Run 'docker-compose down' or close this window.

start http://localhost:8501

echo Monitoring system logs...
docker-compose logs -f api_server

:: 4. The script will wait here as long as the containers are running.
:: When you press Ctrl+C, the command below will run to ensure a clean exit.
echo.
echo Stopping services and cleaning up...
docker compose down
echo Done.

pause
