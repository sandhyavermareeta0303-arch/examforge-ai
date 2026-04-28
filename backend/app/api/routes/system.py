from fastapi import APIRouter

from app.core.config import get_settings
from app.services.llm_client import LLMClientFactory


router = APIRouter()


@router.get("/system/llm-status")
def llm_status() -> dict[str, str | bool | None]:
    settings = get_settings()
    provider = LLMClientFactory().provider_name()
    return {
        "provider": provider,
        "model": settings.openai_model,
        "embedding_model": settings.openai_embedding_model,
        "base_url": settings.openai_base_url,
        "configured": provider != "offline-fallback",
    }
