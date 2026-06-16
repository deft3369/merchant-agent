@echo off
cd /d "%~dp0\.."
set GH=C:\Program Files\GitHub CLI\gh.exe

echo ========================================
echo   Merchant Agent - Go Live
echo ========================================
echo.

"%GH%" auth status >nul 2>&1
if errorlevel 1 (
  echo [1/3] GitHub login required
  echo.
  "%GH%" auth login --hostname github.com --git-protocol https --web
  if errorlevel 1 (
    echo Login failed or cancelled.
    pause
    exit /b 1
  )
) else (
  echo [1/3] GitHub already logged in
)

echo.
echo [2/3] Push to GitHub...
git remote get-url origin >nul 2>&1
if errorlevel 1 (
  "%GH%" repo create merchant-agent --public --source=. --remote=origin --push
) else (
  git push -u origin main
)
if errorlevel 1 (
  echo Push failed.
  pause
  exit /b 1
)

echo.
echo [3/3] Open Render deploy page...
start https://dashboard.render.com/select-repo?type=web
echo.
echo In Render:
echo   1. Connect merchant-agent repo
echo   2. Add env: LLM_BASE_URL, LLM_MODEL, LLM_API_KEY
echo   3. Deploy
echo.
echo GitHub repo:
"%GH%" repo view --web
pause
