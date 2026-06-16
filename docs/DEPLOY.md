# 部署到 Render（本机不用跑服务）

## 前置条件

- GitHub 账号
- [Render](https://render.com) 账号
- DeepSeek API Key（与本地 `.env` 相同）

## 步骤

### 1. 推送代码到 GitHub

```powershell
cd C:\Users\16604\Projects\merchant-agent
git init
git add .
git commit -m "feat: merchant ops agent v0.3 with RAG"
```

在 GitHub 新建仓库 `merchant-agent`，然后：

```powershell
git branch -M main
git remote add origin https://github.com/你的用户名/merchant-agent.git
git push -u origin main
```

### 2. 在 Render 创建 Web Service

1. 登录 Render → **New +** → **Web Service**
2. 连接你的 `merchant-agent` 仓库
3. Render 会自动读取根目录 `render.yaml`
4. 在 **Environment** 添加：

| 变量 | 值 |
|------|-----|
| `LLM_BASE_URL` | `https://api.deepseek.com/v1` |
| `LLM_MODEL` | `deepseek-chat` |
| `LLM_API_KEY` | 你的密钥 |

5. 点击 **Deploy**

### 3. 验证

部署完成后得到地址，例如 `https://merchant-agent-xxxx.onrender.com`：

- 健康检查：`/api/health`
- 演示页：`/demo`
- API 文档：`/docs`

> 免费档冷启动约 30–60 秒，首次打开请耐心等待。

### 4. 写入作品集

编辑 `portfolio/src/data/projects.ts` 中「商户运营管家」：

```typescript
github: "https://github.com/你的用户名/merchant-agent",
link: "https://merchant-agent-xxxx.onrender.com/demo",
```

## 常见问题

**构建失败**：确认 `runtime.txt` 与 `requirements.txt` 在仓库根目录。

**503 DeepSeek**：Render 服务器在海外，一般能直连 API；检查 Key 与余额。

**演示页连不上**：演示页已自动使用当前域名，部署后无需改 `demo/index.html`。
