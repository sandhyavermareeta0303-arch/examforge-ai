from openai import OpenAI

from app.core.config import get_settings


OFFLINE_SENTINELS = {"", "offline", "fake", "fallback", "none", "your_openai_api_key", "change-me"}


class LLMClientFactory:
    def __init__(self) -> None:
        self.settings = get_settings()

    def create_client(self) -> OpenAI | None:
        key = (self.settings.openai_api_key or "").strip()
        base_url = (self.settings.openai_base_url or "").strip()
        if not base_url and key.lower() in OFFLINE_SENTINELS:
            return None
        if not (key or base_url):
            return None
        return OpenAI(
            api_key=key or "local-dev",
            base_url=base_url or None,
        )

    def provider_name(self) -> str:
        key = (self.settings.openai_api_key or "").strip().lower()
        base_url = self.settings.openai_base_url or ""
        if base_url and "11434" in base_url:
            return "ollama"
        if base_url:
            return "openai-compatible"
        if key and key not in OFFLINE_SENTINELS:
            return "openai"
        return "offline-fallback"
