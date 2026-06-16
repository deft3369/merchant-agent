from ..llm import chat_completion

SUMMARY_SYSTEM = """你是电商客服主管助手。根据客服与买家的对话记录，输出 JSON（只输出 JSON，不要 markdown）：
{
  "topic": "咨询主题",
  "customer_intent": "客户诉求一句话",
  "resolution_status": "resolved|pending|escalated",
  "key_points": ["要点1", "要点2"],
  "follow_up": ["待跟进事项"],
  "summary": "50字以内对话摘要"
}"""


async def summarize_chat(dialogue: str, channel: str = "") -> str:
    prefix = f"渠道：{channel}\n" if channel else ""
    user = f"{prefix}对话记录：\n{dialogue}"
    return await chat_completion(SUMMARY_SYSTEM, user)
