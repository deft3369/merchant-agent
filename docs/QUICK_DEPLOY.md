# 3 分钟上线清单

本地代码已提交到 Git，`.env` 和 `.github-token` 不会上传。

---

## 若 GitHub 网页登录超时（你目前的情况）

Clash/VPN 可能拦截了 GitHub OAuth。用 **Token 方式** 推送（更稳）：

### 第 1 步：创建 GitHub Token（手机或浏览器均可）

1. 打开 https://github.com/settings/tokens
2. **Generate new token (classic)**
3. 勾选 **repo** 权限 → Generate
4. 复制 token（`ghp_` 开头）

### 第 2 步：一键推送

```powershell
cd C:\Users\16604\Projects\merchant-agent
copy .github-token.example .github-token
notepad .github-token
```

在 `.github-token` 里**只粘贴 token 一行**，保存后双击：

```
scripts\push-with-token.bat
```

会自动创建 `merchant-agent` 仓库并推送代码。

---

## 备选：不推 GitHub，直接部署 Vercel

```powershell
cd C:\Users\16604\Projects\merchant-agent
npx vercel login
npx vercel --prod
```

然后在 Vercel 控制台 → Settings → Environment Variables 添加：

- `LLM_BASE_URL` = `https://api.deepseek.com/v1`
- `LLM_MODEL` = `deepseek-chat`
- `LLM_API_KEY` = 你的密钥

演示页：`https://你的项目.vercel.app/demo`

---

## 第 2 步：部署到 Render（推 GitHub 之后）

1. 打开 https://dashboard.render.com/select-repo?type=web
2. 连接 **`merchant-agent`** 仓库
3. 添加环境变量（同上 3 个 LLM 变量）
4. Deploy → 访问 `/demo`

---

## 第 3 步：写入作品集

```typescript
github: "https://github.com/你的用户名/merchant-agent",
link: "https://你的部署地址/demo",
```
