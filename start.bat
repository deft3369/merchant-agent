@echo off
cd /d "%~dp0"
if not exist .venv (
  echo Creating virtual environment...
  python -m venv .venv
  .venv\Scripts\pip install -r requirements.txt -q
)
echo.
echo [1/2] Testing DeepSeek connection...
.venv\Scripts\python scripts\test_deepseek.py
if errorlevel 1 (
  echo.
  echo DeepSeek test failed - often caused by Clash/VPN fake-ip.
  echo See docs\TROUBLESHOOTING.md
  echo.
  choice /C YN /M "Start server anyway (demo UI only until network fixed)"
  if errorlevel 2 exit /b 1
)
echo.
echo [2/2] Starting server at http://127.0.0.1:8000
echo Open http://127.0.0.1:8000/demo in browser, or visit http://127.0.0.1:8000/docs
echo Press Ctrl+C to stop.
.venv\Scripts\uvicorn src.main:app --host 127.0.0.1 --port 8000 --reload
pause
