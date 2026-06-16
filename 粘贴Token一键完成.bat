@echo off
chcp 65001 >nul
cd /d "%~dp0\.."
set GH=C:\Program Files\GitHub CLI\gh.exe

echo.
echo  ==========================================
echo    只需粘贴一次 Token，其余全自动
echo  ==========================================
echo.
echo  第1步：浏览器已打开 GitHub 生成 Token 页面
echo        点 Generate token，复制 ghp_ 开头的密钥
echo.
start https://github.com/settings/tokens/new?scopes=repo&description=merchant-agent
echo.
set /p TOKEN=第2步：把 Token 粘贴到这里，然后回车：

if "%TOKEN%"=="" (
  echo 未输入 Token，已退出。
  pause
  exit /b 1
)

echo %TOKEN%| "%GH%" auth login --with-token
if errorlevel 1 (
  echo Token 登录失败，请检查网络或 Token 是否有效。
  pause
  exit /b 1
)

echo.
echo [OK] GitHub 已登录，正在创建仓库并推送...
git remote get-url origin >nul 2>&1
if errorlevel 1 (
  "%GH%" repo create merchant-agent --public --source=. --remote=origin --push
) else (
  git push -u origin main
)

if errorlevel 1 (
  echo 推送失败。
  pause
  exit /b 1
)

echo.
echo [OK] 代码已推到 GitHub！
"%GH%" repo view --json url -q .url
echo.
echo 正在打开 Render 部署页...
start https://dashboard.render.com/select-repo?type=web
echo.
echo Render 里添加 3 个环境变量后点 Deploy：
echo   LLM_BASE_URL = https://api.deepseek.com/v1
echo   LLM_MODEL    = deepseek-chat
echo   LLM_API_KEY  = 你的 DeepSeek 密钥
echo.
pause
