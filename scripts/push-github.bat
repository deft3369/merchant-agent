@echo off
cd /d "%~dp0"

echo === Merchant Agent: GitHub Push ===
echo.

if not exist .git (
  git init
  git branch -M main
)

git add .
git status -sb

echo.
set /p MSG=Commit message [feat: merchant ops agent v0.3]: 
if "%MSG%"=="" set MSG=feat: merchant ops agent v0.3 with RAG

git commit -m "%MSG%" 2>nul
if errorlevel 1 (
  echo Nothing new to commit, or commit failed.
)

where gh >nul 2>&1
if errorlevel 1 (
  echo.
  echo GitHub CLI not found. Install: winget install GitHub.cli
  echo Then run: gh auth login
  echo Create repo on github.com named merchant-agent, then:
  echo   git remote add origin https://github.com/YOUR_USER/merchant-agent.git
  echo   git push -u origin main
  pause
  exit /b 1
)

gh auth status >nul 2>&1
if errorlevel 1 (
  echo Please login first: gh auth login
  pause
  exit /b 1
)

git remote get-url origin >nul 2>&1
if errorlevel 1 (
  echo Creating GitHub repo merchant-agent ...
  gh repo create merchant-agent --public --source=. --remote=origin --push
) else (
  git push -u origin main
)

echo.
echo Done. Open repo: gh repo view --web
pause
