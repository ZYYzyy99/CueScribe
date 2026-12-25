@echo off
chcp 65001 >nul
echo ============================================
echo   CueScribe - Local Lecture Note Workspace
echo ============================================

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
)

echo Starting server at http://127.0.0.1:8000 ...
start "" http://127.0.0.1:8000
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
pause
