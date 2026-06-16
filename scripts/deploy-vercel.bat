@echo off
cd /d "%~dp0\.."

echo === Deploy merchant-agent to Vercel ===
echo.

if not exist .env (
  echo Missing .env - copy from .env.example and fill LLM_API_KEY
  pause
  exit /b 1
)

echo Pulling env from .env ...
for /f "usebackq tokens=1,* delims==" %%A in (".env") do (
  if /I "%%A"=="LLM_BASE_URL" set LLM_BASE_URL=%%B
  if /I "%%A"=="LLM_MODEL" set LLM_MODEL=%%B
  if /I "%%A"=="LLM_API_KEY" set LLM_API_KEY=%%B
)

echo Login if needed: npx vercel login
call npx vercel link --yes 2>nul
call npx vercel env add LLM_BASE_URL production < NUL
call npx vercel env add LLM_MODEL production < NUL
call npx vercel env add LLM_API_KEY production < NUL

echo.
echo Deploying...
call npx vercel --prod --yes

echo.
echo Open /demo on the URL above when deploy finishes.
pause
