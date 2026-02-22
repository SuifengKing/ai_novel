@echo off
echo ========================================
echo AI Novel Tool Backend - Production Environment
echo ========================================
echo.
echo Starting production environment...
echo Database: ai_novel
echo Config file: .env (default)
echo.

cd /d E:\some_code\ai_novel_v2\backend

REM Set production environment variables
REM Using default .env configuration file
REM ENV_FILE is not set, so it will use default configuration

echo Environment variables:
echo (Using default configuration from .env)
echo.

echo Starting FastAPI server...
echo URL: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.

E:\some_code\ai_novel_v2\venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause