# 带你做「商户运营管家」— 分步教程

> 目标：做出一个能演示、能写进作品集的 MVP（**不必本地跑大模型**）。

**低配电脑**：直接看 [CLOUD_ONLY.md](./CLOUD_ONLY.md)。

---

## 第 0 步：理解这个项目在做什么

**商户运营管家** = 帮电商卖家自动完成运营杂活的 AI 助手。

课程里用 Coze/Dify 搭工作流；我们用 **Python + FastAPI** 做同样的事，好处是：

- 你能看懂每一行代码
- 能放 GitHub，面试官能跑
- 以后可以无缝迁到 Dify

---

## 第 1 步：环境准备（约 15 分钟）

> 没有好显卡 / 不想本地跑 AI？**跳过 1.3 Ollama**，改用 [CLOUD_ONLY.md](./CLOUD_ONLY.md) 里的云端 API 或 Dify。

### 1.1 检查 Python

```powershell
python --version
```

需要 **3.10+**。

### 1.2 创建虚拟环境并安装依赖

```powershell
cd C:\Users\16604\Projects\merchant-agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 1.3 配置云端大模型（推荐，不占用本机算力）

1. 注册 [DeepSeek](https://platform.deepseek.com) 或 [硅基流动](https://cloud.siliconflow.cn)
2. 创建 API Key
3. 复制并编辑 `.env`：

```powershell
copy .env.example .env
```

`.env` 示例：

```env
LLM_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
LLM_API_KEY=你的密钥
```

<details>
<summary>可选：本地 Ollama（仅配置较好的电脑）</summary>

1. 下载：https://ollama.com  
2. `ollama pull qwen2.5:7b`  
3. `.env` 使用 Ollama 默认配置  

</details>

---

## 第 2 步：跑通第一个接口（约 10 分钟）

### 2.1 启动后端

```powershell
uvicorn src.main:app --reload
```

### 2.2 打开 API 文档

浏览器访问：**http://127.0.0.1:8000/docs**

### 2.3 测试「评论分析」

在 Swagger 里找到 `POST /api/review/analyze`，填入：

```json
{
  "product_name": "无线蓝牙耳机",
  "review": "音质不错，但是戴久了耳朵疼"
}
```

点 Execute，应该返回 JSON 分析结果。

**如果报错**：检查 Ollama 是否在运行（任务栏有 Ollama 图标）。

---

## 第 3 步：理解代码结构（你要能讲清楚）

```
用户请求 → FastAPI 路由 → tools/xxx.py → llm.py → Ollama/API → 返回结果
```

| 文件 | 作用 |
|------|------|
| `src/main.py` | 定义 3 个 API 路由 |
| `src/llm.py` | 统一调用大模型（换模型只改 .env） |
| `src/tools/review.py` | 评论分析：写 system prompt + 调 LLM |
| `src/tools/copywriter.py` | 营销文案生成 |
| `src/tools/complaint.py` | 投诉分类 |

**核心技术**：Prompt Engineering + OpenAI 兼容 API + FastAPI。

---

## 第 4 步：用演示页面体验（约 5 分钟）

1. 保持 `uvicorn` 在运行
2. 用浏览器打开 `demo/index.html`（双击即可）
3. 切换三个 Tab，点按钮测试

---

## 第 5 步：你自己动手改（练习）

### 练习 1：改 Prompt

打开 `src/tools/copywriter.py`，把文案风格改成「更年轻化」或「更专业」，保存后 uvicorn 会自动重载，再试一次。

### 练习 2：加第四个功能「客服对话摘要」✅ 已完成

已实现 `POST /api/chat/summary`，演示页「客服摘要」Tab 可直接试用。

### 练习 3：接真实数据 ✅ 已完成

已实现 `POST /api/review/batch` 与 `GET /api/samples/reviews`，演示页「批量报告」Tab 可加载示例并导出 JSON。

---

## 第 6 步：写进作品集

### 6.1 推送到 GitHub

```powershell
cd C:\Users\16604\Projects\merchant-agent
git init
git add .
git commit -m "feat: merchant ops agent MVP"
# 在 GitHub 新建仓库后
git remote add origin https://github.com/你的用户名/merchant-agent.git
git push -u origin main
```

### 6.2 更新个人站

编辑 `portfolio/src/data/projects.ts`，找到「商户运营管家」，改成：

```typescript
github: "https://github.com/你的用户名/merchant-agent",
link: "https://你的演示地址",  // 可选
```

### 6.3 作品集描述建议

> 基于 FastAPI 的电商运营智能体 MVP，实现评论情感分析、营销文案生成、投诉自动分类三大模块，对接 Ollama 本地大模型，支持 OpenAI 兼容 API 切换。

---

## 第 7 步：升级路线（做完 MVP 之后）

| 阶段 | 加什么 | 对应课程 |
|------|--------|----------|
| v0.2 | 客服对话批量分析、海报生成 | 课程电商场景 |
| v0.3 | 私有知识库 RAG（店铺 SOP、平台政策） | 课程第 2 点 ✅ |
| v0.4 | 迁到 Dify 工作流可视化 | 课程 Coze/Dify |
| v1.0 | Docker 部署 + 前端美化 | 企业级交付 |

---

## 常见问题

**Q: Ollama 很慢？**  
换小模型：`ollama pull qwen2.5:3b`，`.env` 里改 `LLM_MODEL=qwen2.5:3b`。

**Q: 想用 DeepSeek？**  
`.env` 改为 DeepSeek 的 base_url 和 api_key。

**Q: 和 Coze/Dify 有什么区别？**  
逻辑一样，只是 Coze/Dify 用拖拽，这里用代码。你学会代码版，迁平台很快。

---

下一步你可以告诉我：**第 2 步启动时有没有报错**，我帮你排查；或者你说「帮我加客服摘要功能」，我们继续一起做。
