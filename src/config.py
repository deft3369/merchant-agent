from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    llm_base_url: str = "https://api.deepseek.com/v1"
    llm_model: str = "deepseek-chat"
    llm_api_key: str = ""
    # true=走系统代理，false=直连；留空则自动（有 HTTP(S)_PROXY 时用代理）
    llm_trust_env: bool | None = None
    http_proxy: str = ""
    https_proxy: str = ""


settings = Settings()
