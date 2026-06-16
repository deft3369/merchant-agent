# 低配电脑 / 不在本地跑大模型 — 三种方案

你的电脑不需要跑 AI 模型。下面三种方式**都不需要 Ollama**，按省事程度排序。

---

## 方案一：纯网页，零代码（最省事，贴合课程）

直接用课程里的平台，浏览器操作即可：

| 平台 | 地址 | 说明 |
|------|------|------|
| **Dify 云版** | https://cloud.dify.ai | 注册即用，搭工作流 |
| **Coze** | https://www.coze.cn | 国内访问方便 |

### 在 Dify 里做「商户运营管家」MVP

1. 注册 Dify 云版
2. 新建「聊天助手」或「工作流」应用
3. 写 3 个能力（可用 3 个应用，或 1 个工作流里 3 个分支）：
   - **评论分析**：系统提示词参考 `src/tools/review.py` 里的 `REVIEW_SYSTEM`
   - **营销文案**：参考 `src/tools/copywriter.py`
   - **投诉分类**：参考 `src/tools/complaint.py`
4. 发布应用，拿到分享链接 → 写进作品集 `link` 字段

**优点**：不装 Python、不装 Ollama、不占本机算力  
**缺点**：代码在平台上，GitHub 可放「配置说明 + 截图 + Prompt 文档」

---

## 方案二：云端 API + 本机只跑轻量后端（推荐有 Python 基础）

大模型在**云端**算，你电脑只跑 FastAPI（很轻，1GB 内存够用）。

### 步骤

1. **注册云端 API**（任选一个）：
   - [DeepSeek](https://platform.deepseek.com) — 便宜，常有免费额度
   - [硅基流动](https://cloud.siliconflow.cn) — 有免费模型

2. **配置 `.env`**（不要用 Ollama）：

```env
LLM_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
LLM_API_KEY=你的密钥
```

3. **只装 Python 依赖，不装 Ollama**：

```powershell
cd C:\Users\16604\Projects\merchant-agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
# 编辑 .env 填入 API Key
```

4. **启动**（占用资源很小）：

```powershell
uvicorn src.main:app --reload
```

5. 打开 http://127.0.0.1:8000/docs 或 `demo/index.html` 测试

**费用**：按调用量计费，MVP 调试一般几毛钱到几块钱。

---

## 方案三：整个项目部署到云端（本机完全不跑）

把 FastAPI 部署到 **Render**（免费档），你只打开浏览器访问。

### 步骤概要

1. 代码推到 **GitHub**
2. 注册 [Render](https://render.com)
3. New → Web Service → 连接你的 `merchant-agent` 仓库
4. 配置：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
   - **环境变量**：`LLM_BASE_URL`、`LLM_MODEL`、`LLM_API_KEY`（同上）
5. 部署完成后得到 `https://xxx.onrender.com`
6. 作品集里填这个地址

项目根目录已包含 `render.yaml`，连接仓库后 Render 可自动识别。

**注意**：Render 免费档冷启动可能要等 30–60 秒。

---

## 怎么选？

| 你的情况 | 推荐 |
|----------|------|
| 完全不想碰代码 | **方案一 Dify/Coze** |
| 想学代码、电脑能跑 Python | **方案二 云端 API** |
| 电脑很弱、还想有 GitHub 项目 | **方案三 部署 Render** |

---

## 常见问题

**Q: 云端 API 要钱吗？**  
DeepSeek / 硅基流动新用户通常有免费额度，MVP 阶段用量很小。

**Q: 没有 GPU 能学这门课吗？**  
能。课程后期项目也多用 API 或云平台，本地 Ollama 只是可选方案。

**Q: demo/index.html 连云端部署的后端？**  
把 `demo/index.html` 里的 `const API = "http://127.0.0.1:8000"` 改成你的 Render 地址即可。

---

下一步：告诉我你选 **方案一 / 二 / 三**，我按你选的继续带你做（例如帮你写 Dify 的 Prompt，或检查 Render 部署）。
