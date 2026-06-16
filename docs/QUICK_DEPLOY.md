# 3 分钟上线清单

本地代码已提交到 Git，`.env` 不会上传（已在 `.gitignore`）。

## 第 1 步：推到 GitHub（约 2 分钟）

### 方式 A：网页创建仓库（推荐）

1. 打开 https://github.com/new
2. 仓库名填 **`merchant-agent`**，选 **Public**，**不要**勾选「Add README」
3. 创建后，在 PowerShell 执行（把 `你的用户名` 换成 GitHub 用户名）：

```powershell
cd C:\Users\16604\Projects\merchant-agent
git remote add origin https://github.com/你的用户名/merchant-agent.git
git push -u origin main
```

浏览器会弹出 GitHub 登录，按提示完成即可。

### 方式 B：安装 GitHub CLI 后一键推送

```powershell
winget install GitHub.cli
gh auth login
cd C:\Users\16604\Projects\merchant-agent
scripts\push-github.bat
```

---

## 第 2 步：部署到 Render（约 3 分钟）

1. 打开 https://dashboard.render.com/register
2. 登录后 → **New +** → **Web Service**
3. 连接刚创建的 **`merchant-agent`** 仓库
4. Render 会自动读取 `render.yaml`，确认后点 **Apply**
5. 在 **Environment** 添加 3 个变量：

| Key | Value |
|-----|-------|
| `LLM_BASE_URL` | `https://api.deepseek.com/v1` |
| `LLM_MODEL` | `deepseek-chat` |
| `LLM_API_KEY` | 你的 DeepSeek 密钥（与本地 `.env` 相同） |

6. 点 **Deploy**，等待约 3–5 分钟

部署成功后地址类似：`https://merchant-agent-xxxx.onrender.com`

- 演示页：`/demo`
- 健康检查：`/api/health`

> 免费档首次打开可能要等 30–60 秒（冷启动）。

---

## 第 3 步：写入作品集

编辑 `portfolio/src/data/projects.ts`，找到「商户运营管家」：

```typescript
github: "https://github.com/你的用户名/merchant-agent",
link: "https://merchant-agent-xxxx.onrender.com/demo",
```

保存后重新部署作品集（Vercel）即可。

---

## 已完成的本地工作

- [x] Git 初始化 + 首次提交（33 个文件）
- [x] `.env` 已排除，不会泄露 API Key
- [x] `render.yaml` / `runtime.txt` 部署配置就绪
- [x] 演示页自动适配 Render 域名（无需改代码）
