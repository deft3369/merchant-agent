from ..llm import chat_completion
from ..rag.retriever import retrieve

QA_SYSTEM = """你是电商店铺运营助手。请仅根据提供的知识库片段回答用户问题。
要求：
1. 回答简洁、可执行，分点说明更佳
2. 必须标注依据来源（文档名）
3. 若知识库中没有相关信息，明确回复「知识库中未找到相关规定」，不要编造"""


async def ask_knowledge(question: str, top_k: int = 3) -> dict:
    chunks = retrieve(question, top_k=top_k)
    if chunks:
        context = "\n\n".join(
            f"【来源：{item['source']}】\n{item['text']}" for item in chunks
        )
    else:
        context = "（知识库为空或未检索到相关片段）"

    user = f"知识库片段：\n{context}\n\n用户问题：{question}"
    answer = await chat_completion(QA_SYSTEM, user)

    return {
        "answer": answer,
        "sources": [
            {
                "source": item["source"],
                "excerpt": item["text"][:160] + ("…" if len(item["text"]) > 160 else ""),
            }
            for item in chunks
        ],
    }
