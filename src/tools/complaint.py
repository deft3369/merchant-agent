from ..llm import chat_completion

COMPLAINT_SYSTEM = """你是客服质检助手。将客户投诉分类并给出处理建议。
只输出 JSON（不要 markdown）：
{
  "category": "物流|质量|售后|价格|其他",
  "urgency": "low|medium|high",
  "summary": "一句话概括",
  "reply_suggestion": "建议回复话术（礼貌、可执行）"
}"""


async def classify_complaint(complaint: str, order_id: str = "") -> str:
    user = f"订单号：{order_id or '无'}\n投诉内容：{complaint}"
    return await chat_completion(COMPLAINT_SYSTEM, user)
