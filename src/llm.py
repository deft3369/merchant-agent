import httpx

from .config import settings


def _client_kwargs() -> dict:
    trust_env = settings.llm_trust_env
    if trust_env is None:
        trust_env = bool(settings.http_proxy or settings.https_proxy)

    kwargs: dict = {"timeout": 120.0, "trust_env": trust_env}
    proxy = settings.https_proxy or settings.http_proxy
    if proxy:
        kwargs["proxy"] = proxy
    return kwargs


async def chat_completion(system: str, user: str) -> str:
    """调用 OpenAI 兼容接口（DeepSeek 等）。"""
    if not settings.llm_api_key or "在这里" in settings.llm_api_key:
        raise ValueError("请先在 .env 中配置 LLM_API_KEY")

    payload = {
        "model": settings.llm_model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0.3,
    }
    headers = {"Authorization": f"Bearer {settings.llm_api_key}"}
    url = f"{settings.llm_base_url.rstrip('/')}/chat/completions"

    try:
        async with httpx.AsyncClient(**_client_kwargs()) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
    except httpx.ConnectError as exc:
        raise ConnectionError(
            "无法连接 DeepSeek API。若使用 Clash/VPN，请关闭 fake-ip 或将 api.deepseek.com 设为直连；"
            "也可尝试关闭代理后重试。详见 docs/TROUBLESHOOTING.md"
        ) from exc
    except httpx.HTTPStatusError as exc:
        detail = exc.response.text[:200]
        raise RuntimeError(f"DeepSeek 返回错误 {exc.response.status_code}: {detail}") from exc

    return data["choices"][0]["message"]["content"].strip()
