@echo off
cd /d "%~dp0\.."
set GH=C:\Program Files\GitHub CLI\gh.exe
set TOKEN_FILE=%~dp0..\.github-token

echo === Push with GitHub Token ===
echo.

if not exist "%TOKEN_FILE%" (
  echo Missing .github-token file.
  echo.
  echo 1. Open https://github.com/settings/tokens
  echo 2. Generate new token ^(classic^), check "repo"
  echo 3. Copy .github-token.example to .github-token and paste token
  echo.
  pause
  exit /b 1
)

type "%TOKEN_FILE%" | "%GH%" auth login --with-token
if errorlevel 1 (
  echo Token login failed.
  pause
  exit /b 1
)

echo Token OK. Creating repo and pushing...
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
echo Done! Repo URL:
"%GH%" repo view --json url -q .url
echo.
echo Next: open Render to deploy
start https://dashboard.render.com/select-repo?type=web
pause
