@echo off
echo ========================================
echo AI Novel Tool Backend - Test Environment
echo ========================================
echo.
echo Starting test environment...
echo Database: ai_novel_test
echo Config file: .env.test
echo.

cd /d E:\some_code\ai_novel_v2\backend

REM Set test environment variables
REM Specify to use .env.test configuration file
set ENV_FILE=.env.test

echo Environment variables set:
echo ENV_FILE=%ENV_FILE%
echo.

echo Starting FastAPI server...
echo URL: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.

E:\some_code\ai_novel_v2\venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause