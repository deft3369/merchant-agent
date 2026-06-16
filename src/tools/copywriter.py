from ..llm import chat_completion

COPY_SYSTEM = """你是电商文案专家。根据商品信息生成营销卖点文案。
要求：标题 1 条（≤20字），卖点 3-5 条（每条≤15字），详情段落 1 段（80-120字）。
语气：清晰、有转化力，避免夸张违禁词。"""


async def generate_copy(
    product_name: str,
    category: str = "",
    features: str = "",
    target_audience: str = "",
) -> str:
    user = f"""商品名：{product_name}
类目：{category or '未指定'}
特点：{features or '未指定'}
目标人群：{target_audience or '未指定'}"""
    return await chat_completion(COPY_SYSTEM, user)
