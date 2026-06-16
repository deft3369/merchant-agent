@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo.
echo  ============================================
echo    商户运营管家 - 一键上线（不用懂 Git）
echo  ============================================
echo.
echo  我会帮你打开网页，你只需要点几下鼠标。
echo.
pause

echo [1/4] 正在打包代码（不含密钥）...
powershell -NoProfile -Command ^
  "$root='%CD%'; $zip=Join-Path $root 'merchant-agent-上传包.zip'; if(Test-Path $zip){Remove-Item $zip -Force}; $items=Get-ChildItem -Force | Where-Object { $_.Name -notin '.venv','.env','.github-token','merchant-agent-上传包.zip' }; Compress-Archive -Path ($items | ForEach-Object FullName) -DestinationPath $zip -Force; Write-Host 'OK:' $zip"

echo.
echo [2/4] 打开 GitHub 创建仓库页面...
start https://github.com/new
echo.
echo  >>> 在网页上：
echo      仓库名填： merchant-agent
echo      选 Public，不要勾选 README
echo      点 Create repository
echo.
pause

echo [3/4] 打开上传文件页面...
echo  >>> 创建仓库后，点 "uploading an existing file"
echo  >>> 把文件夹里的 merchant-agent-上传包.zip 拖进去上传
echo      （或解压后上传所有文件）
echo.
explorer "%CD%"
pause

echo [4/4] 打开 Render 部署页面...
start https://dashboard.render.com/select-repo?type=web
echo.
echo  >>> 在 Render：
echo      1. 用 GitHub 登录，连接 merchant-agent 仓库
echo      2. 环境变量添加 3 个（和本地 .env 一样）：
echo         LLM_BASE_URL = https://api.deepseek.com/v1
echo         LLM_MODEL    = deepseek-chat
echo         LLM_API_KEY  = 你的 DeepSeek 密钥
echo      3. 点 Deploy，等 3-5 分钟
echo      4. 打开 https://你的地址.onrender.com/demo
echo.
echo  完成后把 Render 地址发给我，我帮你写进作品集。
echo.
pause
