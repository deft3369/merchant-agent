import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .config import settings
from .llm import chat_completion
from .tools.batch_review import analyze_reviews_batch
from .tools.complaint import classify_complaint
from .tools.copywriter import generate_copy
from .tools.knowledge import ask_knowledge
from .tools.review import analyze_review
from .tools.summary import summarize_chat
from .rag.loader import KNOWLEDGE_DIR, load_chunks

app = FastAPI(
    title="商户运营管家 MVP",
    description="电商运营智能体：评论分析、批量报告、营销文案、投诉分类、客服摘要、知识库问答",
    version="0.3.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DEMO_DIR = Path(__file__).resolve().parents[1] / "demo"
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
if DEMO_DIR.is_dir():
    app.mount("/demo-static", StaticFiles(directory=DEMO_DIR), name="demo-static")


class ReviewRequest(BaseModel):
    product_name: str = ""
    review: str = Field(..., min_length=1)


class CopyRequest(BaseModel):
    product_name: str = Field(..., min_length=1)
    category: str = ""
    features: str = ""
    target_audience: str = ""


class ComplaintRequest(BaseModel):
    order_id: str = ""
    complaint: str = Field(..., min_length=1)


class ChatSummaryRequest(BaseModel):
    channel: str = ""
    dialogue: str = Field(..., min_length=1)


class ReviewItem(BaseModel):
    product_name: str = ""
    review: str = Field(..., min_length=1)


class BatchReviewRequest(BaseModel):
    product_name: str = ""
    reviews: list[ReviewItem] = Field(..., min_length=1, max_length=20)


class KnowledgeAskRequest(BaseModel):
    question: str = Field(..., min_length=1)
    top_k: int = Field(default=3, ge=1, le=8)


def _load_sample(name: str) -> dict:
    path = DATA_DIR / "samples" / name
    if not path.is_file():
        raise HTTPException(status_code=404, detail=f"sample file not found: {name}")
    return json.loads(path.read_text(encoding="utf-8"))


@app.get("/")
async def root():
    return {
        "name": "商户运营管家 MVP",
        "version": "0.3.0",
        "endpoints": {
            "review": "POST /api/review/analyze",
            "review_batch": "POST /api/review/batch",
            "copy": "POST /api/copy/generate",
            "complaint": "POST /api/complaint/classify",
            "chat_summary": "POST /api/chat/summary",
            "knowledge_ask": "POST /api/knowledge/ask",
            "knowledge_sources": "GET /api/knowledge/sources",
            "samples_reviews": "GET /api/samples/reviews",
            "samples_chats": "GET /api/samples/chats",
            "health": "GET /api/health/deepseek",
            "demo": "/demo",
            "docs": "/docs",
        },
    }


@app.get("/demo")
async def demo_page():
    index = DEMO_DIR / "index.html"
    if not index.is_file():
        raise HTTPException(status_code=404, detail="demo/index.html not found")
    return FileResponse(index)


@app.get("/api/health")
async def health():
    return {"ok": True, "model": settings.llm_model, "provider": "deepseek"}


@app.get("/api/health/deepseek")
async def health_deepseek():
    try:
        reply = await chat_completion("你是助手。", "回复：连接成功")
        return {"ok": True, "reply": reply}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/review/analyze")
async def api_review(body: ReviewRequest):
    try:
        result = await analyze_review(body.review, body.product_name)
        return {"ok": True, "result": result}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.post("/api/copy/generate")
async def api_copy(body: CopyRequest):
    try:
        result = await generate_copy(
            body.product_name,
            body.category,
            body.features,
            body.target_audience,
        )
        return {"ok": True, "result": result}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.post("/api/complaint/classify")
async def api_complaint(body: ComplaintRequest):
    try:
        result = await classify_complaint(body.complaint, body.order_id)
        return {"ok": True, "result": result}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.post("/api/chat/summary")
async def api_chat_summary(body: ChatSummaryRequest):
    try:
        result = await summarize_chat(body.dialogue, body.channel)
        return {"ok": True, "result": result}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.post("/api/review/batch")
async def api_review_batch(body: BatchReviewRequest):
    try:
        reviews = [item.model_dump() for item in body.reviews]
        result = await analyze_reviews_batch(reviews, body.product_name)
        return {"ok": True, "count": len(reviews), "result": result}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.get("/api/samples/reviews")
async def api_samples_reviews():
    return _load_sample("reviews.json")


@app.get("/api/samples/chats")
async def api_samples_chats():
    return _load_sample("chats.json")


@app.get("/api/knowledge/sources")
async def api_knowledge_sources():
    files = sorted(
        str(path.relative_to(KNOWLEDGE_DIR)).replace("\\", "/")
        for path in KNOWLEDGE_DIR.rglob("*")
        if path.is_file() and path.suffix.lower() in {".md", ".txt"}
    )
    return {"files": files, "chunks": len(load_chunks())}


@app.post("/api/knowledge/ask")
async def api_knowledge_ask(body: KnowledgeAskRequest):
    try:
        result = await ask_knowledge(body.question, body.top_k)
        return {"ok": True, "sources": result["sources"], "result": result["answer"]}
    except ConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
