from ..llm import chat_completion

REVIEW_SYSTEM = """你是电商运营分析助手。根据用户提供的商品评论，输出 JSON 格式的分析结果（只输出 JSON，不要 markdown）：
{
  "sentiment": "positive|neutral|negative",
  "summary": "一句话总结",
  "pain_points": ["痛点1", "痛点2"],
  "suggestions": ["运营建议1", "运营建议2"]
}"""


async def analyze_review(review: str, product_name: str = "") -> str:
    user = f"商品：{product_name or '未指定'}\n评论：{review}"
    return await chat_completion(REVIEW_SYSTEM, user)
