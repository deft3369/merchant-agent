"""快速测试 DeepSeek 是否配置正确。用法：python scripts/test_deepseek.py"""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.config import settings
from src.llm import chat_completion


async def main() -> None:
    if not settings.llm_api_key or "在这里" in settings.llm_api_key:
        print("请先在 .env 里填写 LLM_API_KEY（DeepSeek 密钥）")
        print("获取地址：https://platform.deepseek.com/api_keys")
        sys.exit(1)

    print(f"模型: {settings.llm_model}")
    print(f"接口: {settings.llm_base_url}")
    print("正在请求 DeepSeek…")

    reply = await chat_completion(
        "你是助手，用一句话回答。",
        "说一句：DeepSeek 连接成功",
    )
    print("\n回复：", reply)
    print("\n✓ DeepSeek 配置正常，可以启动 uvicorn 了。")


if __name__ == "__main__":
    asyncio.run(main())
