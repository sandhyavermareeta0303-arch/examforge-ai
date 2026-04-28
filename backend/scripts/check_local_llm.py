from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from pydantic import ValidationError

from app.core.config import get_settings
from app.services.llm_client import LLMClientFactory


def main() -> None:
    try:
        settings = get_settings()
    except ValidationError:
        print(
            {
                "configured": False,
                "message": "Create backend/.env first. See docs/local-llm-setup.md for the minimum Ollama configuration.",
            }
        )
        return
    provider = LLMClientFactory().provider_name()
    print(
        {
            "provider": provider,
            "model": settings.openai_model,
            "embedding_model": settings.openai_embedding_model,
            "base_url": settings.openai_base_url,
            "configured": provider != "offline-fallback",
        }
    )


if __name__ == "__main__":
    main()
