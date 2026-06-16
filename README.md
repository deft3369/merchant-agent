# 商户运营管家 MVP

电商运营智能体最小可用版本，对应尚硅谷课程 **「项目一：商户运营管家」** 的 MVP 实现。

## 功能

| 模块 | 说明 |
|------|------|
| 评论分析 | 情感倾向、痛点提炼、运营建议 |
| 批量报告 | 多条评论一键生成情感分布与运营行动项 |
| 营销文案 | 根据商品信息生成标题、卖点、详情 |
| 投诉分类 | 分类 + 紧急程度 + 建议回复话术 |
| 客服摘要 | 对话记录结构化摘要与待跟进事项 |
| 知识库问答 | 基于店铺 SOP 的 RAG 检索问答（退货、物流、客服规范） |
| 结果导出 | 演示页一键下载 JSON 报告 |

## 技术栈

- **Python 3.10+**
- **FastAPI** — Web API
- **httpx** — 调用大模型（OpenAI 兼容接口）
- **Ollama**（推荐）或 DeepSeek / 通义等 API

## 快速开始

> **电脑配置不好？** 不必本地跑大模型。请看 **[docs/CLOUD_ONLY.md](docs/CLOUD_ONLY.md)**（云端 API / Dify / Render 部署）。

### 1. 安装依赖

```powershell
cd C:\Users\16604\Projects\merchant-agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. 配置大模型（低配机请用云端 API，不要装 Ollama）

复制 `.env.example` 为 `.env`，填入 **DeepSeek** 或 **硅基流动** 的密钥（见 `docs/CLOUD_ONLY.md`）。

```powershell
copy .env.example .env
```

**仅高配电脑可选**：本地 Ollama（`ollama pull qwen2.5:7b`）。

### 3. 启动服务

```powershell
uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

浏览器打开：

- API 文档：http://127.0.0.1:8000/docs
- 演示页面：http://127.0.0.1:8000/demo

### 4. 测试接口

```powershell
curl -X POST http://127.0.0.1:8000/api/review/analyze ^
  -H "Content-Type: application/json" ^
  -d "{\"product_name\":\"蓝牙耳机\",\"review\":\"音质好但佩戴不舒服\"}"
```

## 项目结构

```text
merchant-agent/
├── src/
│   ├── main.py          # FastAPI 入口
│   ├── config.py        # 环境配置
│   ├── llm.py           # 大模型调用
│   ├── rag/             # 知识库加载与检索
│   └── tools/           # 业务能力
├── data/
│   ├── knowledge/       # 店铺 SOP（RAG 知识库）
│   └── samples/         # 示例评论与客服对话
├── demo/index.html      # 演示页（6 个功能 Tab）
├── render.yaml          # Render 一键部署
└── docs/DEPLOY.md       # 部署教程
└── docs/GUIDE.md        # 分步教程（带你做）
```

## 与课程的关系

| 课程要求 | MVP 状态 | 下一步 |
|----------|----------|--------|
| Coze/Dify 工作流 | 用代码实现同等能力 | 可迁移到 Dify 可视化编排 |
| 私有知识库 | RAG 问答（店铺 SOP） | 换向量库 / 接 Dify |
| 电商多场景 | 6 个核心场景 | 海报生成、迁 Dify 工作流 |

## 作品集

完成后把 GitHub 地址填到个人站 `src/data/projects.ts` 里「商户运营管家」的 `github` 字段。
