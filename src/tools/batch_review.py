from ..llm import chat_completion

BATCH_SYSTEM = """你是电商运营分析助手。根据多条商品评论，输出整体分析报告。
只输出 JSON（不要 markdown）：
{
  "total": 评论条数,
  "sentiment_distribution": {"positive": 数量, "neutral": 数量, "negative": 数量},
  "top_pain_points": ["共性痛点，最多5条"],
  "highlights": ["好评亮点，最多5条"],
  "action_items": ["可执行运营建议，3-5条"],
  "items": [
    {"index": 1, "product_name": "商品名", "sentiment": "positive|neutral|negative", "summary": "该条一句话总结"}
  ]
}"""


async def analyze_reviews_batch(
    reviews: list[dict[str, str]],
    product_name: str = "",
) -> str:
    lines: list[str] = []
    for i, item in enumerate(reviews, start=1):
        name = item.get("product_name") or product_name or "未指定"
        text = item["review"]
        lines.append(f"{i}. 商品：{name}\n   评论：{text}")

    header = f"主商品：{product_name}\n" if product_name else ""
    user = f"{header}共 {len(reviews)} 条评论：\n\n" + "\n\n".join(lines)
    return await chat_completion(BATCH_SYSTEM, user)
